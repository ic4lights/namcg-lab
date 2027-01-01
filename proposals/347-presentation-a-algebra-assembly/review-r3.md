VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0

## Verdict

The round-3 package is mathematically sound and every round-2 finding is closed, but one stated operator identity at payload L86 uses `\mathsf{\Pi}_k` while L17/L30 declare `\mathsf{\Pi}_a=-i\mathsf{T}_a` with the graph tilt, and the tilt term drops from the commutator only under a hypothesis on `\chi` that L84 implies but does not state — a notation/wording item, routed to the researcher rather than closed with a bare ACCEPT.

## Source reading

**Digest + targeted reads.** No full scan; I did not read every file in the manifest and claim none was.

Compact digest read first: head `14819d7dfd07b95a85f2f243c95959199769141f`, tree-hash `ecf9b244a9979c28`, chapters-hash `8e8e175fecfbea94`, 30 files, `dirty-chapters: no`. Protocol 3(c) is not engaged (no definition, assumption, scope or status change), ordinal 244 is not a 3(a) boundary (debt pinned at 238, next boundary 248), and the `dirty-chapters` flag would not have triggered a scan anyway. I did not rely on `make_digest --check` as evidence of freshness.

Files read in full or in the relevant range: `CLAUDE.md`, `MILESTONE.md`, `scratch/digest.md`, `proposals/347-presentation-a-algebra-assembly/proposal-r3.md` (101,697 B, sha1 `eb36b411866291b908a440858ecdff18427c5ad0`), `review-r2.md` (49,677 B, sha1 `41e1f75298dd8511…`), `review-r1.md`, `payload_src_347_r3.tex` (6,899 B, sha1 `9da332c8a05bc43baab6e3f60902fdf49fcf62e9`), `verify_347_r3.py` (46,201 B, sha1 `8279e28461f8b5ac…`; L105-138, L300-404, L478-530, L543-631, L700-943), `make_payload_347_r3.py` (19,734 B; L39-60, L137-156, L270-292, L329, L382-400), `ast_scan_347_r3.py` (7,715 B), `scripts/payload_kit.py` (`GuardConfig` L100-118, `guards()` L118-162, `compile_cert` L340-424), `chapters/appH-microscopic-proofs.tex` (L12-30, L205-232, L3570-3600, L3843-3856, L3896-3927, L4012-4027, L4100-4139, L4225-4320, L10680-10700), `chapters/ch06-entanglement-equilibrium.tex` L155-194, `chapters/ch17-agenda.tex` L400-414 and L703-767, `reports/ledger.md`.

No file was unreadable. All 13 pins in the proposal's reproduction pack match the live tree byte-for-byte.

Live tree at review time: HEAD `14819d7dfd07b95a85f2f243c95959199769141f`, branch `local/gpu`, `git status --porcelain` returns 12 untracked lines all inside `proposals/347-presentation-a-algebra-assembly/`, `git diff --check` rc=0 silent. **`chapters/appH-microscopic-proofs.tex` is still at PRE** — 1,859,491 B, sha1 `c83805d5152d5c2c58ecc1c6548cef8b57923af5`, 11,571 CRLF, no BOM. The payload is **not** integrated. I ran no git write command, created no `.claude/state` file, and wrote only under `scratch/gk347r3/`.

## Claim under review

**Problem A (infrared dictionary). Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.**

Quoted verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L15-17:

> `\paragraph{Ledger label.}`
> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved; the general matrix-to-modular map, a sub-problem of the second for the chains that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model.`

The original target of this package is **route (b) sub-problem 1**, appH L4264-4267: "For the chains that use the Presentation-A algebra of Definition~\ref{def:rhoD}, route~(b) includes two sub-problems: constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre".

The round-3 claim is a single new paragraph, `\paragraph{Slice generators and relations on nonconstant backgrounds (formal continuation; bounded)}`, making four bounded statements about generators and relations on the slice one-particle space (slice, momenta, centre, cut, plus the cut/momenta non-commutation), with an exhaustive denial clause and one scoped status sentence. It explicitly does **not** claim to construct the Presentation-A algebra, to derive `ass:dictionary`, or to extend the centre beyond first order.

## Checks performed

### 1. Reproduction pack re-run (duty 1)

Backups taken **before** running the generator and patcher: `scratch/gk347r3/BAK_appH-spliced-347-r3.tex`, `BAK_verify_347_r3.py`, `BAK_output_verify_347_r3.txt`, `BAK_output_payload_347_r3.txt`, `BAK_output_ast_scan_347_r3.txt`.

| script | rc | result |
|---|---|---|
| `patch_verify_347_r3.py` | 0 | "edits applied: 7", "post-conditions OK; AST parses", `verify_347_r3.py` 39,241 → 46,201 B; the regenerated file is **byte-identical** to my backup |
| `verify_347_r3.py` | 0 | **305 checks / 278 PASS / 27 CTRL FIRED / 0 FAIL / 0 CTRL VACUOUS / 0 CTRL DEAD**, elapsed 203.6 s, `RESULT: ALL CHECKS AND CONTROLS PASS` |
| `make_payload_347_r3.py` | 0 | SELFTEST PASS (23 controls); PRE pin OK; INS 7,010 B sha1 `36f64282b901737dee5b74def412678bcd0dfa3e`; payload guards CLEAN; extra guards CLEAN; 43/43 package guards fired; POST 1,866,501 B sha1 `ba6c21aceb7e5730…`; **63 controls fired, 0 dead**; idempotent |
| `ast_scan_347_r3.py` | 0 | failures 0, `AST SCAN PASS`, 16 PASS / 0 FAIL |

Timing-normalised `verify` stdout is **byte-identical** to the persisted `output_verify_347_r3.txt` (normalised sha1 `ddf73017170b5b8f87479171fe3396f1d30c1184`, 18,252 B both); the raw diff is 25 lines, every one a wall-clock stamp. `make_payload` stdout is identical modulo paths. No mismatch of any kind.

### 2. Out-of-repo compile certificate (duty 2)

I ran the certificate myself rather than trusting the persisted output. `scratch/gk347r3/rerun_cert.txt` is **byte-identical** to `output_cert_347_r3.txt` in every field:

- targeted hash `ba6c21aceb7e573075d0961fd2ae91aa75bdd46b`, 1,866,501 B
- sequence pdflatex; bibtex; pdflatex; pdflatex, rc = `[0, 0, 0, 0]`
- undefined citations **0**, undefined references **0**, multiply defined **0**, `"There were undefined"` **0**, bibtex `Warning--` **0**
- Overfull hbox: **total 1, > 2.0pt 0, max 0.245pt**
- **728 pages, 5,041,223 bytes**
- probes: `Slice generators and relations` 1, `conjugated lift` 1, `homomorphism of Boolean algebras` 1, `the defect is not the transport` 1, `as an operator algebra` 2, `paragraph leaves Problem` 3
- throwaway repo `git diff --check` rc=0, 0 lines; trailing-space control rc=2 → FIRED; scratch trees removed True; `CERT PASS`

**Probe-count accuracy note, resolved.** The kit flattens with `flat = re.sub(r'\s+',' ', re.sub(r'-\s*\n\s*','',txt))` and gates on `probe_ok and n > 0` — a *presence* probe, not a count probe. I located all three `paragraph leaves Problem` occurrences in the flattened spliced text: (i) appH L4149 "This beyond-first-order data paragraph leaves…"; (ii) appH L4251-4252 "This state-of-the-Gaussian-action paragraph leaves\nProblem~A OPEN…", visible **only after** whitespace collapsing; (iii) the payload's new POST L4361-4362 "The slice-generators\nparagraph leaves Problem~A OPEN…". In the **raw** source the count is 2 (L4149 and L4362); after hyphen-deletion still 2 (no line ends in a hyphen before a line starting with "paragraph"); after flattening 3. So the probe does correctly detect the payload's new closing sentence, and the 2→3 inflation is a pre-existing appH line break, not a payload artefact. `as an operator algebra` = 2 raw and flattened, matching payload L6 and L102.

### 3. Independent re-derivation of the central mathematics (duty 3)

I did not inherit either predecessor version of any equation. Two witness scripts, both under `scratch/gk347r3/`.

**`gk_r3_identity.py` → `out_gk_r3_identity.txt`.** NEW-1 on three witnesses (generic `ρ(x)`; `1+sin²x+e^{−2x}`; `sqrt(1+cos²x)`), all True: `S = ρ^{−1/2}(−i∂)ρ^{1/2}` equals the plain lift plus the symmetrisation shift; the shift is nonzero; shift-only minus `S` equals `i f′ ≠ 0` (this is the round-2 error, and it is genuinely false); `S` is skew with **no** residual bulk term; `S` is not symmetric; the plain lift's residual is exactly `i(∂ρ)fg`, i.e. `i∂log ρ` per unit weight, and nonzero; the reverse conjugation `ρ^{1/2}(−i∂)ρ^{−1/2} = S + i∂log ρ`; the two conjugation directions differ; and **the shift alone is symmetric** — so the word "alone" in the payload is load-bearing and correct.

**`gk_r3_centre.py` → `out_gk_r3_centre.txt`. 41 checks, 0 FALSE, `CENTRE + NEW-1 RE-DERIVATION PASS`.** Written from the definitions. Two drafts of this script failed for reasons internal to the script, which I record because they are the kind of error that hides a real check: the first used `th[0,0]` (the zero diagonal of an antisymmetric bivector) in every `B` block, making (d) and (f) vacuously true, and used `W = 1+u = ρ_ε²` as the pairing weight while building the shift from `d log ρ_ε`; the second forgot to series-expand `B_j` in `ε` because `ε` sits inside a denominator, so `.coeff(eps,1)` returned 0. Both fixed; the corrected run is the one above.

What the 41 checks establish:

- **(I1)-(I14), NEW-1.** `P† = −P + i∂log ρ` is *exhibited* with the explicit concomitant `K = −i f g ρ`, not assumed. `S† = −S`. `P` alone is not skew, its defect being exactly `i(∂ρ)fg`, which per unit weight is the multiplication operator `i∂log ρ`. The shift is a multiplication operator and hence symmetric. The mechanism: `P† + P = i∂log ρ` and `Shift† = Shift`, so `S† = −P + (i/2)∂log ρ = −S` — the shift cancels **exactly half** of the plain lift's defect. The conjugated and shift forms are equal. The shift term is nonzero, so nothing is vacuous. The reverse conjugation is `S + i∂log ρ` and differs from `S`. The same three statements are re-checked with the payload's own weight `ρ_ε = (1+|∇Γ_ε|²)^{1/2}`.
- **(II-a1)-(II-a8), the displayed expansion.** From `Γ_ε = εH_1+ε²H_2+ε³H_3` and `ρ_ε = (1+|∇Γ_ε|²)^{1/2}`: `[ε⁰]=[ε¹]=0`, `[ε²]=½|∇H_1|²`, `[ε³]=∇H_1·∇H_2` — the payload's L54-55 display exactly. Beyond the display, `[ε⁴] = H_1'H_3' + ½|∇H_2|² − ¼|∇H_1|⁴`, confirming my independent hand value. `ρ_ε = 1 + ½ε²|∇H_1|² + ε³∇H_1·∇H_2 + O(ε⁴)` matches appH L4103-4106, and `ρ_ε` and `log ρ_ε` agree through `ε³` and differ at `ε⁴` by `|∇H_1|⁴/8` — which is precisely why the pack's G4 (verify L753-760) checks that `ρ` and `log ρ` agree at `O(ε²)`, `O(ε³)` and differ at `O(ε⁴)`. The payload's use of `log ρ_ε` is the right object, since appH L4117 defines `B^μ = −iX_ε^{μβ}∂_β log ρ`.
- **(II-b1)-(II-b3), `div X_ε^μ = 0`.** Verified at every order in `ε`, with the mechanism being antisymmetric `θ_0^{αβ}` against the symmetric Hessian `∂_α∂_β σ^μ` — which is appH L4113-4115's own stated explanation, reproduced rather than quoted. Non-vacuity control: a symmetric bivector gives `∂²f ≠ 0`.
- **(II-c1)-(II-c6), the bulk term.** `B_1 = 0` and `B_2 = −(i/2)θ_0^{μβ}∂_β|∇H_1|²` against the graph density, reproducing the values **recorded at appH L4123-4124**. My independent `B_3 = −i[θ_0∂(∇H_1·∇H_2) + ½θ_0(∂v_1)∂|∇H_1|²]`. `B_2` non-vacuous. `B_1 = 0` because `log ρ_ε` starts at `ε²`, not by a cancellation in `X` (the `ε`-coefficient of `X` is nonzero). Truncating `X → θ_0` leaves `B_1, B_2` unchanged and changes `B_3` — the disclosed m4 limitation, quantitatively real and honestly scoped at verify L726-727.
- **(II-d1)-(II-d3), the momentum shift.** `−(i/2)∂_β log ρ_ε` has zero `ε⁰` and `ε¹` parts, its `ε²` coefficient is `−(i/4)∂|∇H_1|²`, and it first becomes nonzero at the **same** order `ε²` as `B`. So payload L59's "the momentum shift likewise begins at second order" is exact, not approximate.
- **(II-e1)-(II-e7), density sensitivity.** Against the cut Jacobian density `J_ε = 1 − ε div v_1` the bulk term is `O(ε)` with `ε¹` coefficient `iθ_0∂(div v_1)`, matching appH L4120; with `j_1 = −div v_1 = −½θ_0F` it becomes `(i/2)θ_0∂(θ_0F)`, matching appH L4121. Against the graph density the correction is `O(ε²)`, matching appH L3911. The two densities put the bulk term at **different orders**, which is exactly payload L60-63 and is the reason L22-23 and L105-106 can say "does not extend the centre beyond first order" while still computing `B_2`. That apparent tension is therefore resolved, not glossed.

**Does the payload sentence state exactly this and nothing stronger?** Payload L46-52 asserts three things: (i) the `ρ_ε^{1/2}`-conjugated lift is the plain lift plus the symmetrisation shift; (ii) its formal adjoint for the bilinear pairing `∫u v ρ_ε` is minus itself with no residual bulk term; (iii) the plain lift **alone** leaves the residual `i∂_β log ρ_ε`. All three verified, and all three are the weakest true form. The payload claims no self-adjointness, existence, convergence, positivity or boundedness — L99-100 denies all four explicitly.

**No sign or convention conflict with the manuscript.** appH L3904-3906 states the bulk term as `−iX_ε^μ·∇ρ/ρ` for the dressed derivative; the pack's G5 (verify L846-857) uses `D = +iX·∇` with `D† = −D − iX·∇log ρ` and verifies `u D(v)ρ − D†(u)vρ = i div(uvXρ)`; the payload's plain lift is `P = −i∂_β` with `P† = −P + i∂log ρ`. These are the same identity in the two standard sign conventions (`D = −P` for `X = ∂`), which I checked by hand and by computation. The payload names its operator and its pairing explicitly, so a reader can check it.

### 4. The disclosed formatting deviation, clause by clause (duty 4)

**Confirmed real and content-neutral.**

The review-r2 literal snippet's inline body `\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2} =-i\partial_\beta-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\)` is 119 B including the embedded newline (118 B without) against the generator's `max_inline=90`, and it splits an inline group across a line break — both would trip the payload guards. The r3 re-wrap has **51 inline groups, longest body 69 B, 0 spanning a newline**.

Clause-by-clause against the review-r2 snippet on whitespace-flattened text: the review's first line is **byte-identical** to payload L45, which is unchanged context. Clauses B (named as the `ρ_ε^{1/2}`-conjugated lift, written out), E (formal adjoint for the bilinear pairing `∫u v ρ_ε` is minus itself), F (with no residual bulk term) and G (the plain lift **alone** leaves the residual `i∂_β log ρ_ε`) are present in r3 and **absent in r2** — exactly the review's corrections, applied. Clause H (continuing into the `log ρ` display with "Since") is present in both.

The only presentational difference is that the review wrote the identity as one inline equation `= −i∂_β − (i/2)∂_β log ρ_ε`, while r3 writes it as prose naming both summands. Same mathematical content; r3's form additionally names "the plain lift" inside the same sentence, which is what makes the word "alone" at L51 unambiguous.

Token diff of the two changed blocks: r3-only tokens in the NEW-1 block are `{Its, alone, conjugated, plus}`; r2-only are `{\mathsf{\Pi}_\beta, and, whose}`. **The undeclared fifth symbol `\mathsf{\Pi}_\beta` is gone**; `\mathsf{\Pi}` count is 6, matching the pin, with 0 occurrences of `\mathsf{\Pi}_\beta`. In the decision-(ii) block r3 adds only `{an, as, operator}` (the phrase "as an operator algebra") and removes nothing.

Byte accounting re-derived independently: decision (ii) r2 L5-8 = 300 B / 4 lines → r3 L5-9 = 323 B / 5 lines (**+23 B, +1 line**, as claimed); NEW-1 r2 L45-51 = 428 B / 7 lines → r3 L46-52 = 495 B / 7 lines (**+67 B, 0 lines**, as claimed); source 6,809 B / 108 LF → 6,899 B / 109 LF (+90 B, +1 LF); and `src + LF + 2 = INS` holds for both rounds (6809+108+2 = 6919; 6899+109+2 = 7010).

### 5. Earlier findings (duty 5)

| finding | status in r3 | closed by |
|---|---|---|
| **NEW-1** false conjugated-lift identity | **CLOSED** | payload L46-52; re-derived independently (I1-I14 and the three-witness run); `\mathsf{\Pi}_\beta` removed, 0 hits, `\mathsf{\Pi}` pinned at 6 |
| **NEW-2** dead control | **CLOSED** | deleted; verify L129-135 records the deletion, the live control at L136-138 fires; my own AST scan finds 0 tautology candidates in r3 (r2 has 2, both at L107) |
| **NEW-3** name/scope mismatch in G7d | **CLOSED** | verify L596-599 now checks the exact unit-norm identity `defect[0]²+defect[1]²−1 = 0`, with a norm-4 control at L600-602 that can fail; "nonzero for every θ" is proved, not sampled |
| **NEW-4** unfalsifiable disjunctive control | **CLOSED** | replaced by G7e/G7f (L612-621) plus two ratio controls (L622-631); I re-derived `wA = −cos θ`, `wB = −sin θ`, `rA = tan θ`, `rB = cot θ`, and `tan(π/6)−tan(π/3) = −2/√3 ≠ 0`, `cot(π/6)−cot(π/3) = +2/√3 ≠ 0`, so both controls are falsifiable |
| **NEW-5** wrong count 393216 vs 196608 | **CLOSED** | proposal corrected; I re-derived in plain arithmetic: 2^18 = 262144 regions, 2^16 = 65536 images, excess 196608, 4 preimages per class, 6·65536 = 393216 pairs, and 393216 ≠ 196608. Pinned at verify L383-389 with the conjunct `pairs6 != len(coll6)`; L350-357 records the terminology correction and honestly states that the all-collisions test *implies* the pair statement without enumerating the pairs |
| **NEW-5** optional extension | **CLOSED** | all-collisions symmetric difference checked for every colliding region (verify L358-363) with a paired non-vacuity control (L368-373); I hand-verified the mechanism (equal images force agreement on `R ∩` support) |
| **NEW-6** runtime mis-attribution | **CLOSED** | my own run: G8 167.2 s, G6 32.6 s, G2 0.2 s, total 203.6 s, largest other group G1b 2.3 s. The structural claim holds. Timings are declared non-invariants and the stdout normalisation strips them |
| **NEW-7** avenue 1 mislabelled "route (a)" | **CLOSED** | proposal Target and status now reads "Problem A, route (b) sub-problem 1"; the six remaining "route (a)" occurrences are all legitimate. Verified against appH L4256-4272: route (a) at L4257-4262, route (b) sub-problem 1 at L4264-4267, sub-problem 2 at L4268-4272 |
| **NEW-8** "gated on nothing unresolved" | **CLOSED** | replaced (§7) by "gated on the open question of whether the slice-graph dressing reproduces the Darboux-class selection dressing"; claim C13 downgraded to "**conditional**; gated on C4 and on the NEW-8 dressing question". The two remaining occurrences of the old phrase are both descriptions of the correction, not assertions |
| **m2** notation collisions | **CLOSED** | the only residual collision was NEW-1's undeclared `\mathsf{\Pi}_\beta`; removed and pinned. Review-r2 ruling 3 had held m2 not reopened; with NEW-1 fixed there is no fifth symbol |
| **m5** pairing not stated | **CLOSED** | the pairing `∫u v ρ_ε` is stated at L50 and its property is now correct; the false identification that held m5 open is gone. G10's four checks cover every clause of the corrected sentence: G10a/G10a' for "plain lift plus the symmetrisation shift", G10b for "minus itself, with no residual bulk term", G10c plus two controls for "the plain lift alone leaves the residual". Review-r2 ruling 5's condition is therefore satisfied |
| **m10** | **OPEN, and correctly so — r3 does not touch it** | L82-96 and the closer are byte-identical to r2. appH L10690 records that constructing the algebra "with its slice, canonical momenta, state and centre … is not constructed"; the payload denies constructing it (L5-6, L102-103), so appH L10690 remains true after integration |

**No `PRIOR-CLAIM-ERROR`.** `Slice generators and relations`, `conjugated lift`, `symmetrisation shift`, `plain lift`, `homomorphism of Boolean algebras`, `the defect is not the transport`, `P_\epsilon` and `as an operator algebra` are all **0 hits in PRE** and ≥1 in POST. The round-1 and round-2 snippets were never integrated, so nothing merged is wrong. (Round 1's m5 snippet, which carried the false "symmetric" identification, was likewise never integrated.)

### 6. Dead-control rule (duty 6)

My own independent AST scan of all three packs (`scratch/gk347r3/gk_r3_ast.py` → `out_gk_r3_ast.txt`): r3 verify has **80** static `ok`/`ctrl` sites and 278 executed, **0** tautology candidates (no `Or` with a truthy constant, no `And` with a falsy constant, no bare `True` in any condition). r2 has 2, both at L107. r1 has 0. This agrees with the shipped scan.

**Confirmed:** the two surviving `or True` mentions in `verify_347_r3.py` are **L22 and L130, both comment lines**, and `ast_scan_347_r3.py` carries a positive control asserting exactly that, plus a positive control that it finds the r2 defect at L107.

I hand-read all **27** `ctrl` sites. None is an unfalsifiable disjunction. My broad walk flagged one r3 candidate (`ok L196`, 'bareTrue@L198') which the shipped scan does not flag; I traced and dismissed it — the `True` is a **lambda body** (`Pvec(lambda y: True, e)`), a predicate value rather than a disjunctive constant, and the assertion it feeds (`P(∅)=0`, `P(ℝ^d)=I`) is falsifiable. My targeted scan confirms **0 `Or` sites in any r3 `ok`/`ctrl` condition**.

One comment-wording note, not a defect: verify L364-367 describes the G6-NEG non-vacuity control as reporting VACUOUS when "the predicate is satisfied by every record"; the control tests the predicate on one specific on-support pair, so "record" should read "pair". The code is right — it detects both a tautological predicate and the `OFF6`-swallows-`Xneg` mode.

### 7. Counts and item-by-item delta (duty 7)

**ACTUAL counts confirmed: 305 / 278 / 27 / 0 / 0 / 0.** Per-group tallies match the proposal's §3 table exactly: PIN 8/2, G1 120/0, G1b 54/0, G1c 1/1, G1d 1/1, G6 15/3, G2 24/0, G2-controls 1/2, G3 5/2, G3b 1/0, G7 8/7, G8 18/0, G4 9/1, G9 6/2, G5 2/3, G10 5/3.

Delta from 298/274/24, established by **label-set diff r2 → r3** rather than by arithmetic: **added 5 `ok`** (G6-NEG image classes; G6-NEG all-collisions, whose label is a `%` format so it printed as `<fmt>` in the diff; G7d unit norm; G7e; G7f) and **4 `ctrl`** (G6-NEG non-vacuity; G7 G7a-witness ratio; G7 G7b-witness ratio; G7d non-vacuity); **removed 1 `ctrl`** (the dead "anchor uniqueness is load-bearing"), **1 `ctrl`** (the NEW-4 disjunction "a scalar rescaling of the transport datum cannot fix the index mismatch"), **1 `ok`** (the old G7d "nonzero for every θ"). Net **+7 checks, +4 PASS, +3 CTRL** → 305/278/27. Static `ok`/`ctrl` 80/27 confirms.

- **No non-falsifiable added check.** All five added `ok` sites are exact algebraic identities or set-theoretic properties, each either paired with a control that can fail or intrinsically non-vacuous.
- **No stale pinned invariant.** All 13 file pins match. The six token pins re-counted with the generator's own regex `re.escape(tok)+b"(?![A-Za-z])"` give 4/6/2/2/1/1. All 13 ban regexes give 0 hits; all 12 req regexes give ≥1 hit. `ban-selfadj-claim` is `(?i)\b(?:is|are)\s+(?:self-adjoint|hermitian)\b` with a positive control injecting `b" is self-adjoint "` (verify-generator L272, L329) — it correctly targets the *assertion form*, so it does not fire on the payload's "self-adjointness" inside a denial. That is the right design, not a gap.
- **No vacuity-hiding redundant control.** The 27 `ctrl` sites are 27 distinct predicates; the two G6-NEG controls test different vacuity modes and the two G7 ratio controls test different witnesses.

### 8. Independence and scope (duty 8)

- **No status, priority or completion label added, removed or changed.** The payload contains **0** occurrences of `Status:`, `Priority:` or `Completion:`. It contains one `PROGRAMME CONDITIONAL`, one `CRITICAL PATH` and one `OPEN`, all inside the single closing sentence at L107-109, which restates appH L16-17 in substance and **keeps the scope qualifier "for the matrix-derived label"** rather than normalising it. appH L16-17 is untouched by an insertion at L4255.
- **No closure by scope.** The payload denies, individually and explicitly: existence, convergence, positivity, self-adjointness (L99-100); the unresolved resolvent-series convergence of `Q_X` (L100-101); constructing the algebra as an operator algebra on the matrix Hilbert-Schmidt space, and the algebraic inclusion generated by `K_0` or `[\hat X,\Phi]` (L101-104); the reduced state and the modular Hamiltonian of `def:rhoD` (L104-105); extending the centre beyond first order (L105-106); the identification sub-problem (L106); deriving `ass:dictionary` (L106-107). I verified each denial is real: `self-adjoint` occurs **once** in the whole payload and only inside the denial; `Hermitian` 0; `convergen` twice, both denials; `existence` once, in the denial; `positiv` twice, one in the denial and one as "a set of positive spectral measure of `J^Y`", a measure-theoretic condition and not an operator-positivity claim; `DERIVED` and `CLOSED` 0.
- The cut clause's injectivity is correctly conditional: "It is injective, and therefore an isomorphism onto its image, **only if** `\sigma_\epsilon` does not identify two regions that differ on a set of positive spectral measure of `J^Y`; **that condition is not established here**, and it fails outright when the spectral measure of `J^Y` is carried by a finite set" (L76-80). I checked the failure clause independently: if the spectral measure is carried by a finite set `F`, the projection depends only on `F ∩ R`, so two distinct regions with the same trace on `F` give the same projection. Correct.
- **Spacetime stays emergent.** The payload contains **0** occurrences of `metric`, `fundamental`, `emergent`, `spacetime` and `signature`. Every object lives on the slice one-particle space built from `Γ_ε`, `σ_ε`, `ρ_ε`, `X_ε` and `Q_X`. Nothing makes the metric or spacetime fundamental or non-emergent.
- **No new labels, no new citations, no literature claim.** 0 `\label`, 0 `\cite`, 3 `\ref` (`def:rhoD` ×2, `ass:dictionary` ×1), all pre-existing and all confirmed to exist. Because no BibTeX entry is added or changed, `scripts/citecheck.py` is correctly not run, and I claim **no** reference as independently verified beyond label existence. The payload cites no external work, so I verified no external work.
- **Forward references verified against the ledger.** Payload L19-20 "the missing step below names, namely slice, canonical momenta, state and centre" matches appH L4266-4267 verbatim; L103-104 "the algebraic inclusion of the missing step below generated by `K_0` or by `[\hat X,\Phi]`" matches appH L4268-4270, with `K_0` defined at appH L30. Its quoted phrase "up to that tilt and the induced density" (L37) is verbatim appH L3595. Its phrase "the constant-block cut with the region relabelled by the symbol" (L67-68) is verbatim appH L3577-3578 and L3848.
- **Anchor.** The generator's anchor is the **two-line** form `\paragraph{Missing step.}\r\nEither route of the Problem~A item`, unique in PRE (1 hit) and in POST (1 hit), at offset 580010, PRE line 4255, preceded by a CRLF blank line, with 4 `must_fire` controls (L152-156). This is necessary: the **single-line** form `\paragraph{Missing step.}` has **10** hits in appH (L4255, 4316, 7935, 7968, 9252, 10642, 10689, 10900, 11048, 11243).
- **Placement and status-sentence discipline.** The paragraph goes immediately before the Problem A "Missing step." paragraph, after the state-of-the-Gaussian-action paragraph's own closing sentence (appH L4251-4253). The three closing sentences in this region — "This beyond-first-order data paragraph…", "This state-of-the-Gaussian-action paragraph…", and the payload's "The slice-generators paragraph…" — each name their own paragraph and are separated by whole paragraphs. That is the house pattern (appH L3923-3925, L4251-4253) and CLAUDE.md's "close with one scoped status sentence"; it is not a repeated closing line on consecutive paragraphs.
- **No process language.** No "as proposed", "the researcher", "round 2", "the review".
- **Right margin and file hygiene.** My cert run on the spliced file gives Overfull total 1, max 0.245 pt, **0 above 2.0 pt** — no new breach versus the recorded baseline. Payload: 0 non-ASCII, 0 trailing whitespace, no BOM, LF-only source converted to CRLF on splice; appH CRLF 11,571 → 11,681 with the LF count equal, so no mixed endings.
- **No existence, convergence, positivity or self-adjointness claim** anywhere in the payload (verified by exhaustive word scan above).

### 9. The accepted text and the splice (duty 9)

Re-derived independently, not taken from the generator's report:

- `payload_src_347_r3.tex`: 6,899 B, sha1 `9da332c8a05bc43baab6e3f60902fdf49fcf62e9`, 109 LF, no BOM, ASCII-only.
- `INS = CRLF(source) + one CRLF for the blank-line join` = **7,010 B, 110 CRLF, sha1 `36f64282b901737dee5b74def412678bcd0dfa3e`**. (The join adds one CRLF, not two, because the source already ends with a newline.)
- **POST lines 4255-4364 are byte-identical to INS** — same sha1. POST L4254 is the blank line, POST L4364 is the payload's trailing blank, POST L4365 is the anchor.
- PRE 1,859,491 B + INS 7,010 B = POST **1,866,501 B** exactly; `POST[:580010] == PRE[:580010]` and `POST[587020:] == PRE[580010:]`.

The accepted text is exactly `payload_src_347_r3.tex` spliced to POST L4255-4364. One revision is required below, so the corrected pins are given there.

## Findings

### R1 — MINOR (routing: RESEARCHER-DECISION). Payload L84/L86: the cut/momenta commutator carries an unstated hypothesis on `χ`, and `\mathsf{\Pi}_k` is not the `\mathsf{\Pi}_a` the payload declares.

**Location.** `payload_src_347_r3.tex` L84-88, with the declaration at L17 and L30.

**Finding.** L17 and L30 declare the lifted momenta as `\mathsf{\Pi}_a=-i\mathsf{T}_a` with the tilted slice frame `\mathsf{T}_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s` (L28). L86 then states `[M_\chi,\mathsf{\Pi}_k]=i\,\partial_k\chi`. For the **declared tilted** frame I re-derived, and verified computationally for both index values,

```
[M_χ, Π_a] = i(∂_a χ + (∂_a Γ_ε)(∂_s χ)) = i T_a χ,
```

which differs from `i∂_aχ` by `i(∂_aΓ_ε)(∂_sχ)` — **nonzero for a general `χ(y,s)`**. The identity holds exactly when `∂_sχ = 0`. L84 describes `χ` as "a cutoff `\chi` equal to one on the relabelled region", and the relabelled region `\sigma_\epsilon^{-1}(R)` is a subset of the slice-transverse coordinates, so `χ` is naturally fibre-independent and the identity **is true as written** — but the hypothesis is implicit, and L88's "the density term cancelling because it is a multiplication" covers only the *symmetrisation-shift* term, not the tilt term, which is a derivation and drops for a different reason.

The pack verifies the two **untilted** variants: G3a (verify L487-495) for the plain lift `−i∂_k`, and G3a' (L500-507) for the plain lift plus the symmetrisation shift `−(i/2)(∂_k log ρ)`, both with residual exactly 0 and both unconditional. I confirmed all four cases myself: tilted with general `χ(y,s)` fails; tilted with `χ(y)` holds; untilted holds; tilted-plus-symmetrised with `χ(y)` holds. So **the tilted case is correct but untested by the pack**, and the payload does not say which `\mathsf{\Pi}` L86 means.

**Reason this is not blocking.** The claim is true under the payload's own description of `χ`; a careful reader resolves it from L84 alone. The text is byte-identical in r2 and r3, so this is not a round-3 regression, and review-r2 closed B2 on the normal-data comparison (covector `−n_k` versus scalar `−∫_{∂R}μ v_1·n`) rather than on this identity. No label, scope, priority or closure claim depends on it.

**Required action.** Add the hypothesis. Smallest replacement, `payload_src_347_r3.tex` **L84** (current 60 B → 115 B over two lines, +55 B, +1 line):

```
For a cutoff \(\chi\), a function of the slice-transverse coordinates only,
equal to one on the relabelled region,
```

**Resulting pins** (computed, arithmetic verified): source 6,954 B sha1 `6bf6701a95f8703b0e9aa2c8ee42706a717e9b12` (110 LF); `INS` 7,066 B sha1 `4d51a12c0faa0bca31f7125c247f32525b662dfa` (111 CRLF); `POST` 1,866,557 B sha1 `19708bf5648307fe511a6866f51519b108cf5b33` (11,682 CRLF); PRE unchanged at 1,859,491 B sha1 `c83805d5…`; `1,859,491 + 7,066 = 1,866,557`; the payload then occupies **POST L4255-4365** and the anchor moves to **POST L4366**. The revised copy is at `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r3\payload_src_347_r3_fixA.tex` (written under `scratch/`, not in the proposal folder). I re-ran the hygiene suite on it: 0 non-ASCII, no BOM, 0 bare CR, 0 trailing whitespace, 0 `\label`, 0 `\cite`, 3 `\ref` unchanged, 51 inline math groups with longest body 69 B against `max_inline=90`, 3 balanced displays, all six token pins unchanged (4/6/2/2/1/1), all 14 ban patterns 0 hits, all 7 required patterns ≥1 hit, longest source line 80 B (there is no source line-length guard; only `max_inline`). The researcher must re-run `patch_verify_347_r3.py`, `verify_347_r3.py`, `make_payload_347_r3.py`, `ast_scan_347_r3.py` and the certificate, and re-pin PRE/INS/POST.

**Alternative option, same severity.** Leave L84 unchanged and instead disambiguate the operator at L86: write `\mathsf{\Pi}_k` there as the plain lift plus the symmetrisation shift (which is what L48-49 define and what G3a' verifies) rather than as the declared `\mathsf{\Pi}_a`. I favour the L84 clause because it keeps `\mathsf{\Pi}_a=-i\mathsf{T}_a` as the single declared lifted momentum and states the hypothesis on `χ` where `χ` is introduced.

### m-A — MINOR, non-blocking, optional. Payload L15-18: "Four symbols are new here" is contradicted by a fifth symbol.

**Location.** L15-18 (declaration) versus L67, L72, L73, L74 (9 uses of `P_\epsilon`).

**Finding.** The payload declares "Four symbols are new here: the slice tangent frame `\mathsf{T}_a`, the lifted momenta `\mathsf{\Pi}_a=-i\mathsf{T}_a`, the cutoff multiplier `M_\chi` and the symmetrisation shift", then introduces `P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)` at L67 and uses it nine times. `P_\epsilon` does not appear anywhere in appH.

**Reason it is not blocking.** L67 *defines* `P_\epsilon(R)` by equation to the manuscript's existing dressed cut, written `1_{\sigma^{-1}(R)}(J^Y)` at appH L2289, L3577, L3848, L4017 and L4142, and reproduces appH's own descriptive phrase "the constant-block cut with the region relabelled by the symbol" verbatim (appH L3577-3578, L3848). appH L3846 defines `\sigma^\mu=y^\mu+\epsilon v_1^\mu+\epsilon^2 v_2^\mu+O(\epsilon^3)`, so the bare `\sigma` there **is** the dressed coordinate and the payload's `\sigma_\epsilon` is the same object. Under the natural reading — four new *objects*, `P_\epsilon` a new *name* for an existing one — the sentence is accurate. Byte-identical in r2 and r3; caught by neither prior review.

**Optional smallest fix**, if strict exhaustiveness is preferred: delete the word "Four" and write "The symbols new here are:", leaving the list intact. No new physics. I do not require it.

### m-B — MINOR, non-blocking, observation. Notation reuse of `\mu`.

Payload L93 uses `\mu` as a test density (`-\int_{\partial R}\mu\,v_1\cdot n`) while L11-14, L44-58 use `\mu` as a spacetime index (`\sigma_\epsilon^\mu`, `X_\epsilon^{\mu\beta}`, `B^\mu`). This collision is **inherited from the manuscript**, which does the same at appH L4110 versus L4128, eighteen lines apart. The two uses are positionally unambiguous (indexed versus under an integral). No action recommended within this package's scope; changing it would be an editorial change across appH, outside this package.

### m-C — MINOR, non-blocking, proposal-internal. `\section`-1 coverage table has a row that is not payload text.

`proposal-r3.md` §1's table is headed "payload clause (r3 L46-52)" and lists four rows, but the fourth ("the reverse direction is a different operator") is not a payload clause — payload L46-52 says nothing about the reverse conjugation. G10d plus its control (verify L924-930) do verify it, and I re-derived it independently (I10, I11), so the row is accurate as **pack** coverage but mislabelled as payload text. Suggest re-labelling that row's left cell. No manuscript impact.

### m-D — MINOR, non-blocking, proposal-internal. §6 runtime wording is internally muddled.

`proposal-r3.md` §6 says round 2's "under 2s" attribution was "marginally wrong for G1b in both rounds" and then states r2's G1b = 1.6 s "is under 2 s". My own r3 run gives G8 167.2 s, G6 32.6 s, G2 0.2 s, total 203.6 s, largest other group G1b 2.3 s, so "every other group is under 2.5 s" is the honest form and holds. Timings are declared non-invariants and the stdout normalisation strips them, so there is no manuscript impact.

### No blocking or major findings.

## Scope of what is established

**DERIVED, exact, at every order in `ε`, on the slice one-particle space:**
- The slice CCR `[z^a,\mathsf{\Pi}_b]=i\delta_{ab]}` and `[\mathsf{\Pi}_a,\mathsf{\Pi}_b]=0` for the tilted graph frame, with no remainder. (Pack G1/G1b/G1c/G1d, 176 checks; I re-derived the frame tangency and the vanishing of `[z^a,(\partial_a\Gamma_\epsilon)\partial_s]` by hand.)
- The cut relations `P_\epsilon(R)P_\epsilon(R')=P_\epsilon(R\cap R')`, `P_\epsilon(R)^2=P_\epsilon(R)`, `P_\epsilon(R)^*=P_\epsilon(R)`, and that `R\mapsto P_\epsilon(R)` is a homomorphism of Boolean algebras, being the pullback of the constant-block projection-valued measure along `\sigma_\epsilon`. (Pack G6; I verified the set-identity mechanism and the finite-spectral-measure failure clause independently.)
- **NEW-1, the corrected operator algebra**: `S = ρ^{−1/2}(−i∂)ρ^{1/2}` is the plain lift plus the symmetrisation shift; `S` is skew for the bilinear pairing `∫u v ρ_ε` with **no** residual bulk term; the plain lift **alone** leaves the residual `i∂log ρ`; the shift alone is symmetric; the reverse conjugation is `S + i∂log ρ`. Verified by exhibiting the concomitant `K = −i f g ρ` and re-derived on three witnesses and on 14 checks with a generic weight and on the payload's own weight.
- The centre bulk-term identity `B^\mu = −iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon` with `\mathrm{div}\,X_\epsilon^\mu=0` by antisymmetry against the symmetric Hessian, `B_1 = 0` and `B_2 = −(i/2)\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2` against the graph density, reproducing the values recorded at appH L4123-4124, and the momentum shift beginning at the same order `ε²`. All 41 of my centre checks pass.
- The density sensitivity: against the cut Jacobian density the bulk term is `O(ε)` and generally nonzero, against the graph density `O(ε²)`, so the second-order Gauss-law centre depends on the smearing density — reproducing appH L3904-3913 and appH L4119-4125.

**CONDITIONAL, and the payload says so:**
- Injectivity of `R\mapsto P_\epsilon(R)`: "only if `\sigma_\epsilon` does not identify two regions that differ on a set of positive spectral measure of `J^Y`; that condition is not established here".
- The commutator `[M_\chi,\mathsf{\Pi}_k]=i\partial_k\chi`: true as written, conditional on the fibre-independence of `χ` that L84 implies (finding R1).
- The `X_\epsilon\to\theta_0` truncation in the G4 group: order-consistent through `ε²`, changes `B_3` (the disclosed m4 limitation, quantified at verify L771-823 and confirmed by my II-c6).
- The normal-data non-coincidence: bounded to the `d=2` witness plus the covector/scalar type mismatch, "not a classification over all `d` and all `b`" (review-r2 ruling on B2).
- Everything the payload's closer denies: existence, convergence, positivity, self-adjointness; the resolvent-series convergence of `Q_X`; constructing the algebra as an operator algebra on the matrix Hilbert-Schmidt space; the algebraic inclusion generated by `K_0` or `[\hat X,\Phi]`; the reduced state and modular Hamiltonian of `def:rhoD`; extending the centre beyond first order; the identification sub-problem; deriving `ass:dictionary`.

**PROGRAMME CONDITIONAL, still OPEN.** This paragraph is a formal presentation of generators and relations on the slice one-particle space. It narrows route (b) sub-problem 1 by supplying the slice, the momenta, the centre bulk-term identity and the cut, and by showing the cut/momenta defect is a boundary flux whose normal datum is not the recorded transport. It does **not** construct the Presentation-A algebra, does not supply its state, does not resolve the identification, and does not derive `ass:dictionary`. Problem A remains **OPEN, CRITICAL PATH for the matrix-derived label, completion PROGRAMME CONDITIONAL**, and appH L10690's "is not constructed" remains true after integration. **m10 stays OPEN.**

**Open avenues that could still favour the infrared / full-GR derivation**, ranked as I judge them from what I verified (the proposal's own ranked list 1-9 is consistent with the top of this ranking):

1. **The identification sub-problem** (appH L4268-4272): an error-controlled identification of the algebraic inclusion generated by `K_0` (or `[\hat X,\Phi]`) with the modular Hamiltonian `H_D` of a causal diamond, or with `U_ent[I(A:B)]`, for the general non-quadratic matrix model before the composite metric is defined. This is the upstream gating item for route (b) sub-problem 2 and for the Problem G chain, which appH L10689-10690 records as gated by Problem A. Most promising because the payload has now supplied four of the five materials it needs.
2. **The state clause**, the one the payload itself flags as "the one that remains formal" (L24): the resolvent-series convergence of `Q_X` and the reduced state / modular Hamiltonian of `def:rhoD`. Directly on the critical path for the matrix-derived label.
3. **Cut injectivity**: establishing that `\sigma_\epsilon` does not identify two regions differing on a set of positive spectral measure of `J^Y`, which would promote the Boolean-algebra homomorphism to an isomorphism onto its image. Bounded and decidable; the payload shows it fails outright for finite spectral support, so the hypothesis must be about the support of `J^Y`'s spectral measure.
4. **The NEW-8 dressing question**: whether the slice-graph dressing reproduces the Darboux-class selection dressing. This gates claim C13 ("on nonconstant backgrounds") and is the honest condition on the paragraph's title.
5. **Extending the centre beyond first order** in a density-fixed formulation, which L60-63 shows is currently blocked by the density dependence rather than by a computation.
6. **The tilted-frame commutator** with a general `χ`: verifying `[M_\chi,\mathsf{\Pi}_a]=i\mathsf{T}_a\chi` and its surface-density limit for a `χ` with fibre dependence would close the gap R1 identifies at the level of the pack rather than the text.
7. Route (a) remains separately and substantially obstructed in the integrated corpus (appH L4287-4288, the five named supplies and the bounded unattainability derivation under (H1)-(H4)); it is **not** the target of this package and should not be re-scoped as one.

## Recommended disposition

**Revise, then integrate.** The mathematics is verified and the scope is conservatively bounded; integrate only after finding R1 is applied (one clause at L84) and the pack is re-run and re-pinned. Findings m-A through m-D are optional and may be applied in the same pass or declined.

The package is **coherent as bundled**: all five statements share the same slice one-particle space, the same five carried-over symbols (`\sigma_\epsilon`, `\Gamma_\epsilon`, `\rho_\epsilon`, `X_\epsilon`, `Q_X`), the same four declared new symbols, the same density-weighted-adjoint convention as appH L3904-3906 and L4117, and the same necessary source update (a single paragraph inserted at one anchor). No unrelated target is bundled. I would not split it.

**Significance.** This is a real if modest sub-lemma: one computable function `\log\rho_\epsilon` is shown to carry both the centre bulk term and the momentum shift, reconciled through the `\rho^{1/2}`-conjugated lift, and the cut/momenta defect is shown to be a boundary flux whose normal datum is not the recorded transport. It advances route (b) sub-problem 1 by narrowing it and by removing a false identification that would otherwise have entered the status-of-record appendix. It is **not** a closure and does not change any label.

**Not a milestone.** None of M1-M5 fires: (1) no important remaining step for a Chapter 17 critical-path problem is derived — the payload denies constructing the algebra and denying that `ass:dictionary` is derived, and Problem A stays OPEN; (2) no new no-go ruling out a class of routes the manuscript keeps open — the normal-data non-coincidence is a bounded two-witness plus type-mismatch result already adjudicated in round 2; (3) **no already merged or accepted claim is wrong** — the false conjugated-lift identity lived only in the un-integrated round-2 draft of this same proposal (I verified `conjugated lift`, `symmetrisation shift`, `plain lift` and `\mathsf{\Pi}_\beta` are 0 hits in PRE), so trigger 3's immediate stop does not apply and this is the review pipeline working as designed; (4) no status, priority or completion-classification change is proposed; (5) no structural change to the NAMCG core and no scope change making a critical-path dependency optional. `MILESTONE.md` L24-25 places this squarely in "restatements with sharper scope … bookkeeping", which are explicitly not milestones.

**Stop conditions.** `MAX_ROUNDS` is 4 and this is round 3; `PROGRESS` is `improving`, so an extension remains available if the researcher needs one round for R1. `ACCEPTED_BATCH_LIMIT` is unaffected — nothing is integrated yet.

## Corrected snippet

One revision is required. It needs no new physics and adds no assumption beyond what payload L84 already describes; the clause makes that description explicit.

**Finding R1 — `payload_src_347_r3.tex` line 84.** Current (60 B):

```latex
For a cutoff \(\chi\) equal to one on the relabelled region,
```

Replace with (115 B, two lines; +55 B, +1 line):

```latex
For a cutoff \(\chi\), a function of the slice-transverse coordinates only,
equal to one on the relabelled region,
```

Resulting pins, all recomputed and arithmetic-checked:

| quantity | before | after |
|---|---|---|
| `payload_src_347_r3.tex` | 6,899 B, sha1 `9da332c8a05bc43baab6e3f60902fdf49fcf62e9`, 109 LF | 6,954 B, sha1 `6bf6701a95f8703b0e9aa2c8ee42706a717e9b12`, 110 LF |
| `INS` | 7,010 B, sha1 `36f64282b901737dee5b74def412678bcd0dfa3e`, 110 CRLF | 7,066 B, sha1 `4d51a12c0faa0bca31f7125c247f32525b662dfa`, 111 CRLF |
| `POST` | 1,866,501 B, sha1 `ba6c21aceb7e573075d0961fd2ae91aa75bdd46b`, 11,681 CRLF | 1,866,557 B, sha1 `19708bf5648307fe511a6866f51519b108cf5b33`, 11,682 CRLF |
| `PRE` (unchanged) | 1,859,491 B, sha1 `c83805d5152d5c2c58ecc1c6548cef8b57923af5` | same |
| payload occupies | POST L4255-4364 | POST L4255-4365 |
| anchor at | POST L4365 | POST L4366 |

`1,859,491 + 7,066 = 1,866,557`. The revised source is at `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r3\payload_src_347_r3_fixA.tex`; its hygiene suite is clean (0 non-ASCII, no BOM, 0 bare CR, 0 trailing whitespace, 0 `\label`, 0 `\cite`, 3 `\ref`, 51 inline groups with longest body 69 B against `max_inline=90`, 3 balanced displays, all six token pins 4/6/2/2/1/1, all ban patterns 0 hits, all required patterns present, longest source line 80 B). The researcher must re-run `patch_verify_347_r3.py`, `verify_347_r3.py`, `make_payload_347_r3.py`, `ast_scan_347_r3.py` and `python scripts/payload_kit.py cert …` on the new spliced file, and update the PRE/INS/POST pins in the proposal.

**Optional, finding m-A** (not required; smallest fix if strict exhaustiveness is wanted) — `payload_src_347_r3.tex` line 15, delete the word "Four":

```latex
and the state kernel \(Q_X\) of the paragraph above. The symbols new here are:
the slice tangent frame \(\mathsf{T}_a\), the lifted momenta
```

Findings m-C and m-D are inside `proposal-r3.md` only and need no LaTeX. No other change is required, and no change to any label, status, priority or completion classification is proposed or implied.
