VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict

Round 3 applies every r2 correction correctly and introduces no new mathematics, so the central negation stands as verified; the only defects left are three factual pointer/citation errors in the package's own record (one stale appH line cite, one residual leg-numbering ambiguity that r2 M1 named, two internal section pointers), each closable by a verbatim text substitution that needs no new physics.

## Source reading

**Digest + targeted reads. No full scan is claimed.** The protocol-3(a) literal full scan remains UNDISCHARGED and stays re-pinned to ordinal 230 (last literal full scan: ordinal 222 / gk310). This package is `STRUCTURAL` and touches a scope statement, so rule 3(c) applies; I used the accepted substitute (targeted full reads of every relied-on passage plus tree-wide greps) and did not discharge the literal debt. `DIGEST CURRENT` was not relied on for the anchor; the anchor was re-pinned by direct hash.

Read in full this round: `proposal-r3.md` (903 lines), `review-r2.md`, `core-register-319.md`, `core-register-319.pre-r3.md`, `check_319.py`, `MILESTONE.md`, the relevant ranges of `reports/ledger.md`, and the 302 comparison passages.

**Anchor re-pin (STEP 6), direct:** `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex` sha256 `5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a`, 1,797,401 bytes, CRLF 10792, bare LF 0, no BOM. Matches the item-229 POST pin and the pack's constants exactly.

## Claim under review

Package 319 is a `STRUCTURAL - author only` record of a bounded negation for Problem A route (a): under the hypothesis class (H1) exact unital product preservation, (H2) product-level consumption with the unit in the class, (H3a)/(H3b) remainder type, (H4) `Pf Theta != 0`, the obstruction legs (i)-(iv) force `A = 0`, i.e. no assignment of the printed left action `eq:Dmu-Phi` reproduces `eq:Smicro` within the class. It additionally decomposes the route-(a) Missing step (appH L3516-3523) into named supplies O1-O5, with O5 the A-302-2 Presentation-A carrier of `Phi^I{}_A` with its left action, and records the assumption's own kinetic-sign clause as a sixth content (section 5).

Original target, quoted verbatim from appH L15-24: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` **Status: OPEN. Priority: CRITICAL PATH.** No label is changed by this package (it recommends None at L759), and nothing in it makes spacetime or the metric fundamental: the negation removes a route to deriving `ass:dictionary`, it does not promote the metric.

## Checks performed

- **Reproduction pack run first.** `python -I check_319.py` inside the proposal folder: **45 PASS, TOTAL FAILURES: 0, EXIT=0**, exactly the invariant output the pack declares. stdout byte-identical to `check_319_r3_output.txt`; `check_319_output.txt` == `check_319_r2_output.txt` == `check_319_r3_output.txt`. No DEAD control. The script is read-only over `chapters/` (`read_bytes()` only) and contains no mathematics.
- **Shared tooling.** `python scripts/payload_kit.py selftest` -> `SELFTEST PASS (23 positive controls fired)`, EXIT=0. `payload_kit cert`, `citecheck.py` and the right-margin build check are genuinely N/A: the folder holds no generator, no `payload_*.tex`, no spliced file and no new BibTeX record (confirmed by directory listing). `build_319r3.py` and `register_r3_edit.py` are record-construction helpers that write inside the proposal folder; they are not in the declared pack and I did not run them (read-only rule).
- **r2 -> r3 diff (333 lines) reviewed in full.** Changes are exactly the C1-C6 applications, the m5/m6 wording fixes, and round bookkeeping (change-map table, Source-reading round-3 additions, round-3 verification note, Decisions Taken additions, milestone FLAGS note, new "must NOT be asserted" item (i)). **No new mathematics, assumption or derivation step.** The central negation (legs (i)-(iv) giving `A = 0` under (H1),(H2),(H4)) is textually unchanged apart from the (H4) bullet.
- **Snippets applied verbatim.** All four fenced snippets from `review-r2.md`'s "## Corrected snippet" (C1, C2, C3, C6) are present verbatim (whitespace-normalised) in `proposal-r3.md`.
- **Independent re-derivation of the central claim against the corpus.** appH L658-685 read verbatim: appH's (iii) carries BOTH the nondegenerate locus (`Pf Theta = l^2 r^2 != 0` on Omega, `Theta^sharp` invertible, `C_k = 0` forces `A(x) = 0`) and the suppression identity derived from the recorded identity `Theta(v)^T Theta(v) = l^2 (v_2^2 + v_3^2)` times the unit matrix at `v = x`; appH's (v) is the rank-2 fuzzy-sphere zero-defect subclass. So C1/C2/C3 are correct, and isotropy `Theta(v)^T Theta(v) = l^2 r^2 I` is genuinely an extra hypothesis, not implied by `Pf Theta != 0` (I confirmed this numerically at r2 with block pairs (1,1), (1,2), (0.5,2)).
- **Supporting corpus reads (all confirm the package's quotes).** appH L176 (scalarity dichotomy; "they do not exhibit a noncentral condensate of the matrix model of this book"), L182 (`Pf Theta = l^2 (x_2^2 + x_3^2)`), L186 ("The bivector has size l r and varies on the scale r, so the semiclassical regime is r >> l"), L194 (rank 4 needs an infinite-dimensional Hilbert space; the matrix integral does not select the background), L214 (exact commutator identity, "holds exactly because the x_k are quadratic symbols"), L236-240 (frozen-Theta bound `s/r_*`; the trace of the action is not regulated), L242-250 (per-order vanishing; "on the Weyl algebra of this background the error at each order in Theta is exactly zero"; no continuum limit supplied), L3516-3523 (Missing step, route (a), with the integrated (Phi) carrier clause), L8158 (`S_matter` a symbolic placeholder never specified), L8164-8166 (derivative-per-factor star structure; selection constrained but underdetermined), L8168-8169 (embedding ansatz as input, adjoint sense, mismatch `-Theta^{mu nu} Phi A_nu`, central u(1) invisible), L10673-10674 (kinetic-sign no-go and its escapes), L15-24 (Problem A ledger label).
- **Ledger cites re-verified with an LF-only split** (the file holds 4 lone CRs, so a universal-newline read shifts line numbers by +4 and would falsely "correct" the package): L9751 A-302-1 `R0 adopted now (keep the core; pursue A by route (b))`, L9752 A-302-2, L9762 A-303-1 revisit clause, L9772 item 218. All four are exact. Live-series items 227/228/229 are `316-omega-eps`, `317-shale-closed-form-growth-control`, `318-a-smooth-boundary-cut-growth`, all Problem A omega-epsilon first-order chain, so the gamma bullet's "not route-(b) lineage" is accurate (item 226 is the route-(b) sub-problem-2 package).
- **302 comparison verified at source.** `proposals/302-a-route-a-dictionary-scoping/proposal-r2.md` L41-45 (Result 1 lettered list; (Phi) "It is not listed in the audits"), L46-53 (Result 2), L123 under "Negative results" ("No integrated or newly derived statement in the classes read supplies (Phi)"); `proposal-r3.md` L383; `review-r3.md` L1 (`ACCEPT | M5 | AUTHOR-DECISION`) and L118.
- **STEP 5(a) adjudicated by direct tree comparison.** At the current tree appH L7695-7706 is the covariant-completion scope statement ("This is a scope statement; it does not exclude a covariant completion, and Problems B, D and G remain open."), so `appH L7700` is NOT a shift-symmetry cite now. At HEAD (`git show HEAD:chapters/appH-microscopic-proofs.tex`, 1,777,961 bytes vs 1,797,401 in the working tree) L7697-7705 is "In the eta-contracted candidate tested above, the tangent-index connection enters algebraically ... gauge directions of it. Shifts of the form ...". In the current tree that content sits at L7775-7799 (the shift sentence at L7778-7782), with the follow-on "Integrable frames and indefinite gauge kinetic terms" paragraph at L7816-7840. Ruling: 302's cite was accurate against the pre-integration tree and is stale at the current tree; the package reproduces it as if current (finding 1).
- **STEP 4 (r1 regression).** F1-F4 and m1-m5 remain closed: the r2->r3 diff touches no r1-affected passage, the pack's 45 checks (including the r1 snippet verbatim checks) all pass, appH is unedited and at the pinned hash, the Problem A status line is verbatim, and no label, payload or scope changes. `review-r1.md`'s finding list was extracted and tested against the current text rather than re-read line by line.
- **Not verified:** nothing in this package is literature-dependent beyond 302's internal records, so no external fetch was required; no citation was checked against Crossref/arXiv because none is new or changed.

## Findings

**1. minor. `proposal-r3.md` L498 (C6 bullet).** The clause "the shift symmetry recorded at appH L7700" reproduces 302's line cite as if it were current. At the current tree appH L7700 is inside the covariant-completion scope statement; the shift-symmetry content is at appH L7775-7799. *Required action:* re-point the cite and attribute 302's historical line number (Snippet R1 below). This is the originator-flagged item (a); my ruling is that flagging it was right and that it needs the correction, not silence, because the package is the artefact the author acts on.

**2. minor. `proposal-r3.md` L300-301 (per-class applicability note, section 2).** Bare "legs (iii) and (v)" survives here. This is the residual half of r2 M1's second required action ("disambiguate the two leg enumerations"): C2's disambiguation sentence sits in section 3, after first use, and six lines below, at L306, the same bullet list uses appH's numbering explicitly ("appH L674(v) records that for a rank-2 ..."). A reader can therefore take L300-301 to say the rank-2 leg is recorded at the rank-4 background, which is false. The sentence is true under this package's enumeration, so this is a precision defect, not an overclaim; I score it minor rather than keeping it major because M1's substantive content (Result 2 scoping, leg (v) rank-4 restriction, isotropy separated from (H4)) is closed. *Required action:* add the qualifier (Snippet R2). This is the originator-flagged item (b); my ruling is that it does need the qualifier.

**3. minor. Stale internal pointers.** `proposal-r3.md` L63-64 says the per-class applicability note is "in section 3"; it is in section 2 (the note sits at L284-310 under "### 2. Obligation ledger", and "### 3. The bounded negation" starts at L312). `proposal-r3.md` L89 makes the same collective error. `core-register-319.md` row 3 says "per-class note in the r2 proposal, section 3" and the Flags block says "any option in the r2 proposal", both stale round references. All four pre-date r3 and were not flagged in r2. *Required action:* Snippet R3.

No blocking findings. No finding reopens an earlier one.

## Scope of what is established

- **DERIVED, bounded, within the exact hypothesis class:** under (H1), (H2) and (H4), legs (i)-(iv) force `A = 0`, so the printed left action `eq:Dmu-Phi` is not reproducible within the class. Leg (v) additionally requires the isotropy identity `Theta(v)^T Theta(v) = l^2 r^2 I` and holds only at the rank-4 background; the no-semiclassical-suppression statement is scoped to that background and is NOT available at the rank-2 fuzzy-sphere subclass. (H3c) is a corpus-absence clause, not a theorem.
- **CORPUS-ABSENCE only:** O1-O5 record what the corpus does and does not supply; they are not derivations. O5 remains obstructed/unformulable in both the constant-Theta and noncentral rank-4 classes, on different bases in each.
- **CONDITIONAL / datum:** the kinetic-sign clause (section 5) is a datum; appH L10673-10674 records the quadratic-transfer no-go on real data with its escapes listed.
- **OPEN:** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This package closes nothing and changes no label. Route (a) is negated *within the class only*; nothing outside the class is excluded.
- **Relaxations that could still favour the route-(a) derivation, ranked** (per the 2026-10-15 directive): (1) weaken (H1) from exact unital product preservation to preservation up to a controlled remainder, which is the hypothesis the legs actually consume and the one 302's (H)/(W)/(C)/(Err) partials touch; (2) enlarge the field content so that a Presentation-A carrier of `Phi^I{}_A` with a left action exists (option alpha / R1), which is the only route that supplies O5 rather than obstructing it; (3) re-read the connection in the adjoint sense and accept the resulting representation datum (option beta / R2), which trades the left action for a recorded choice; (4) drop (H4) and work on the degenerate locus, where the package records that leg (ii) survives but the suppression identity does not. Option gamma is not a relaxation: it is the already-adopted A-302-1 R0 (continue route (b)), and per ledger L9751 R1c is retained as a live candidate revisited after T1(0).

## Recommended disposition

**Revise, then integrate as-is.** The mathematics needs no further work; apply Snippets R1-R3 verbatim (no new physics, no new assumptions) and the package is ready for the author. The three items are recording-accuracy fixes in a non-manuscript decision-grade record, so they return to the researcher under `RESEARCHER-DECISION`, not to the author. Note that regardless of this flag, a `STRUCTURAL - author only` package stops for the author before any integration, and the option choice it poses (alpha / beta / gamma / delta) is already constrained by A-302-1 (R0 adopted), so it is a direction question rather than a milestone trigger.

**Milestone:** none. No M1-M5 trigger fires on this round: no critical-path step is derived, no label changes, no scope or core-assumption change, and the open item is a direction choice already bounded by an author decision, which `MILESTONE.md` treats as a stop condition rather than a trigger.

**Flag note:** `RESEARCHER-DECISION`, not `AUTHOR-DECISION`. None of the three findings changes a status, priority or completion label, Chapter 17 scope, the critical-path set, a core assumption, or merged text.

## Corrected snippet

**R1 (finding 1).** In `proposal-r3.md`, replace the clause

```
the shift symmetry recorded at appH L7700;
```

with

```
the shift symmetry recorded in the eta-contracted-candidate paragraph (appH L7775-7799 at the current tree, the tangent-index shift sentence itself at L7778-7782, with the follow-on routes at L7816-7840; 302 cites this as appH L7700, which was accurate against the pre-integration tree);
```

and re-wrap the paragraph. Change no other clause.

**R2 (finding 2).** In `proposal-r3.md`, replace

```
legs (iii) and (v) are recorded at
```

with

```
this package's legs (iii) and (v) -- the numbering used here is this package's own and differs from appH's, as disambiguated in section 3 -- are recorded at
```

**R3 (finding 3).** Four substitutions:
- `proposal-r3.md` L63-64: `(see "Per-class applicability" in section 3)` -> `(see "Per-class applicability" in section 2)`
- `proposal-r3.md` L89: `obstruction legs, per-class applicability and ranked relaxations in section 3.` -> `obstruction legs and ranked relaxations in section 3, and per-class applicability in section 2.`
- `core-register-319.md` row 3: `per-class note in the r2 proposal, section 3` -> `per-class note in the r3 proposal, section 2`
- `core-register-319.md` Flags block: `any option in the r2 proposal` -> `any option in the r3 proposal`

After the register edit, re-record the post-edit sha256 and byte count in `register_r3_hashes.txt` and keep `core-register-319.pre-r3.md` pinned as the pre-edit artefact, following the convention the package itself established for m6 (pre-edit `f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69` / 8826 bytes; current post-edit `06e68d5a23ec020641ae74411dd9711a73459b39cf67dc0a72de8d9db3433b52` / 9786 bytes, both independently re-verified correct).

Relevant paths:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/proposal-r3.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/review-r2.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/review-r1.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/check_319.py`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/check_319_r3_output.txt`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/core-register-319.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/core-register-319.pre-r3.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/register_r3_hashes.txt`
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/reports/ledger.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/302-a-route-a-dictionary-scoping/proposal-r3.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/MILESTONE.md`