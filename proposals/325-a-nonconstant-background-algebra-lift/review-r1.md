VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict

The core construction is real and its central identities survive independent re-derivation, but the payload as written asserts three things its hypotheses do not support (a false transfer of two constant-block `ad_1` facts, an unqualified centre identification, and slice/cut statements with no regularity hypothesis on the background profile), so it must be revised before integration.

## Source reading

**Mode: digest + targeted reads. I did NOT perform a literal full scan of `chapters/`.** Protocol 3(a) is **UNDISCHARGED** (last literal scan ordinal 222 / gk310; scan-due ordinal 232). The chunked-scan-agent mechanism remains an open carried author question; I neither discharge it nor decide it.

Digest status: `scratch/digest.md` header read (head `228d735c…`, tree-hash `af113266f16893e2`, chapters-hash `fb57678ad6bc6383`, 30 files, `dirty-chapters: no`). I did not run `make_digest.py` (it writes); I re-derived every pin from live bytes instead, which is stronger:

| file | sha256 (recomputed) | size | matches pack |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` (sha1 `f4f130e1afbcb35ac0be1d6b03c934ebee9630f4`) | 1,811,292 B, 10836 CRLF, no BOM | yes |
| `chapters/ch06-entanglement-equilibrium.tex` | `76319b1dae5402cdeb81ddd59b585feaf55b06b740042007044ba18aa6f4d34a` | 26,809 B | yes |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6` | 40,850 B | yes |
| `reports/graph/frontier.yaml` | `75d800868f12d012d17d9f1977c97c77876bd6d5d54de284a2caaaf2c201745c` | 5,479,653 B | yes |

No file was unreadable.

**Read in full (relevant parts).** appH: L1–40 (ledger label), L118–147 (Weyl data / trace density), L2223–2312 (Darboux paragraph), L2440–2529 (replica data, `(𝓙−𝓜)_f`), L2560–2769 (gauge term of `Q_X`, Weyl functional calculus, `P_ω` at first order), L2878–2937 (slice/momenta/state on the range of `P_ω`, the `b_2≠0` obstruction), L2985–3054 (Gauss law, centre, `α_ε`), L3089–3143 (item 227, `C_2`), L3545–3604 (Missing step, supply verdicts), L4300–4409 (constant-block Jordan cut). ch06 L118–202 (Presentation-A paragraph, `def:rhoD`). ch17 L380–434 and L655–764. ch03 L478–497. `MILESTONE.md` in full. frontier.yaml: both edge blocks (`A.route-b.constant-block-restriction-lift` L5836–5858, sibling L2229–2258) plus bookkeeping greps. ledger.md L9937–9965. `proposals/324-.../review-r1.md` L74–85. `reports/sme-scout-20261229-1113.md`: headings and recommendation (targeted, not full).

**Tree-wide contradiction greps** (substitute protocol): `nonconstant backgrounds` (26 hits, all scoped "They do not …" closings except appH L4392–4396), `electric centre`, `gauge-invariant subalgebra`, `not of the algebra`, `\operatorname{Pf}`, `(2\pi)^{-2}`, `isometr|trace` in ch06. No contradiction with the insertion; three scope-ambiguities recorded at F8.

**Protocol 3(c): I concur it is NOT triggered** by the mandatory payload — the edit is one additive paragraph; no definition, assumption, scope statement or status passage is changed. The optional ch06 edit would trigger it, and it is recorded and not applied.

## Claim under review

**Claim.** Within the Darboux class (coordinate matrices within Hilbert–Schmidt distance of a Darboux tuple, positive-definite `h` and its selection as inputs), at first order in the background gradient, the Presentation-A algebra of `def:rhoD` is constructed on nonconstant backgrounds with slice, cut, canonical momenta, state and centre; the `b_2≠0` support obstruction is a cross-tuple artifact.

**Original target** (appH L3566–3569, verbatim): "For the chains that use the Presentation-A algebra of Definition~\ref{def:rhoD}, route~(b) includes two sub-problems: constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre; and an error-controlled identification …". ch17 L404–409 and L721–723 verified verbatim.

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (appH L16–17, verbatim; quoted in the proposal as L15–17, the paragraph stem being L15).

**Critical-path set re-derived from ch17 `sec:ch17-done` L720–752**: items 1–8 are Problem A (L721–723), B (L724–727), C (L728–731), D1 (L732–737), E (L738–739), F (L740–742), G-derived (L743–746), N (L747–751) → **A, B, C, D1, E, F, G-derived, N**; H, I, J optional (L705). The proposal's re-derivation matches line for line. No label is changed or proposed anywhere in the package.

## Checks performed

**Reproduction pack, re-run in full.**
- `verify_325_r1.py`: exit 0, `--- summary: 50 checks, 0 failures ---`, output **byte-identical** to `output_verify_325_r1.txt` (diff empty). Every numeric control fires: B CTRL1/2/3 at 3.3e-1 / 7.1e-1 / 3.2e-3; C4b nonzero (`I*Derivative(f(x, y), x, (y, 2))/4`); D1 control 1.131; D2a layer bound attained exactly (0.050000 = ε|ζ|); E1d 5.14e-3, E1e 6.58e+0; E2b 0.086 → 0.043. No DEAD control found.
- `scripts/payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0.
- `make_payload_325_r1.py`: exit 0; guards CLEAN; **22** `CTRL-* FIRED`; `G2 … diff: {}` with the CR-eating control `YES`; `G1 one-line stem occurs 9 times; two-line anchor occurs 1 times` with the non-unique splice raising `anchor occurs 9 times`; PRE `f4f130e1…`/1,811,292 B, INS `968af6d8…`/4,905 B/CRLF=77, POST `592801a1…`/1,816,197 B = PRE + INS exactly. Re-run rewrote `appH-spliced.tex` and `output_payload_r1.txt` **byte-identically** (sha1 unchanged: `592801a1…`, `e7cd8dea…`).
- `payload_kit.py cert …`: **CERT PASS**, exit 0, `rc=[0,0,0,0]`, 0 undefined citations / 0 undefined references / 0 multiply defined, `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, 714 pages, probe `constant-block restriction lift in the Darboux class`: **1**, `git diff --check rc=0` with the trailing-space control FIRED, `scratch trees removed: True`. Every value matches `output_cert_r1.txt`. Right-margin discipline satisfied (no box above the 2pt threshold).
- `citecheck.py`: not applicable — the payload contains no `\cite` and no BibTeX entry is added or changed.
- Anchor verified in live bytes: two-line anchor occurs exactly once, at PRE line 3557 → POST line 3634; payload occupies POST 3557–3633; splice is `payload + anchor` with a blank-line join; the Missing-step paragraph is kept verbatim immediately below.
- `git status`: `chapters/` and `bib/` **unmodified**. `reports/ledger.md` (+19) and `reports/graph/frontier.yaml` (+77/−3) carry uncommitted modifications that pre-date this review and are the orchestrator's records for items 231/322/323/324 and the post-332 bookkeeping — not package output. The package touched no manuscript file.

**Independent re-derivations (my own, not the pack's).**
- *Star-product convention.* From `W(f)=∫f̃(k)e^{ik·X̂}`, `[X̂^μ,X̂^ν]=iΘ^{μν}` and BCH exactness on the Darboux tuple, `e^{ik·X̂}e^{il·X̂}=e^{-\frac i2 kΘl}e^{i(k+l)·X̂}`. For plane waves `f=e^{iax}, g=e^{ibx}` the series `Σ_n (1/n!)(i/2)^nΘ^{a_1b_1}⋯` resums to exactly `e^{-\frac i2 aΘb}`, fixing the sign of the first-order term at `+\frac i2Θ^{μν}∂_μf∂_νg`.
- *Load-bearing sign `c_2=-1/8`.* The `n=2` Jordan term is `\frac12·\frac1{2!}(\frac i2)^2Θ^{a_1b_1}Θ^{a_2b_2}(∂_{a_1a_2}f)(∂_{b_1b_2}φ) = -\frac18Θ^{αβ}Θ^{γδ}(∂_α∂_γf)(∂_β∂_δφ)`, i.e. exactly appH L2476 with the corpus sign; a `(-i/2)^n` convention would flip it to `+1/8`. The convention is pinned by the corpus, not imported. Odd Moyal orders cancel in the Jordan combination (`Term_n(φ⋆f)=(-1)^nTerm_n(f⋆φ)`), and for `deg f≤3` the series terminates at `n=2`.
- *`[x,G]_⋆=iθ∂_yG`* exactly (the `n≥2` terms carry `∂∂x=0`), consistent with appH L2463.
- *Slice.* `σ²=y²+ε(θ_0b)_2`, `∂σ²/∂y²=1+O(ε)`, so the zero set is a graph of height `-ε(θ_0b)_2|_Π`; in 2D with `θ_0^{12}=1`, `(θ_0b)_2=-b_1`, giving `y²=εb_1`. The observed `ε³` scaling of the D1 residual is explained correctly: the `ε²` coefficient is `∂_2b_1(y¹,0)·b_1(y¹,0)`, which vanishes for the Gaussian profile used (`∂_2b_1=-y_2b_1`).
- *Tilt identity.* With `u=U(1+εη), v=V(1+εη), w=\sqrt{1+(εη')^2}=1+O(ε²)`, the graph pairing is `∫UV+2ε∫ηUV+O(ε²)`, matching `⟨u,v⟩_Π+ε∫η∂_2(uv)|_Π`; ratio 4.02 is the `O(ε²)` signature. The tilt genuinely requires the bulk-extension (normal-derivative) data, so the proposal's refusal to claim absorbability is correct.
- *Transport formula — independently derived, and the proposal's sketch is incomplete.* For variable `ζ`, the change of variables `u=y+εζ(y)` contributes the density `det(I+ε∇ζ)^{-1}=1-ε\,∇·ζ+O(ε²)`, whose `O(ε)` term does **not** vanish; it combines with `-ε∫ζ·∇w` into `-ε∫∇·(ζw)=-∫_{∂R}(ζ·n)w`. The formula is therefore exact at `ε=0` for smooth `ζ` — but for the reason of the Jacobian cancellation, not because "the profile variation enters the region only at `O(ε²)`" (F7).
- *Centre commutator (basis of F1).* In `Y`'s chart, `J'_μ=M_{σ^μ}` and `ad^X_1f=iθ_0^{αβ}∂_ασ^1∂_βf` exactly for `deg σ≤2` (appH L2290), so `[J'_μ,ad^X_1]f=-iθ_0^{αβ}(∂_ασ^μ)(∂_βσ^1)f = -iθ_0^{1μ}+O(ε)`, i.e. `O(ε)·∂(θ_0b)≠0` generically at first order.
- *Item-227 covariance identity.* `O^{\mathsf T}f(Δ)O=f(O^{\mathsf T}ΔO)` for orthogonal `O` gives `O^{\mathsf T}C_0O=diag(M^{-1/2},M^{1/2})` exactly; E1c is a genuine control.
- *E2c is a tautology*: it compares `∫w(u_1p_2-p_1u_2)` with `∫(√w u_1)(√w p_2)-(√w p_1)(√w u_2)`, identical by `√w·√w=w`; it cannot fail (diff `0.00e+00`). It confirms the stated equivalence but carries no independent information; the substantive momentum evidence is E2a. Recorded, not a defect.
- *D2a's "control"* is a scaling re-run at `ε/2`, not a falsification control; weaker than the B/C/E controls but present.

**Citations.** No new references. The one corpus pointer that is wrong is F5 (the trace record is appH L128–132 and ch03 L480–491, not ch06 L130); the constant `(2\pi)^{-2}|\operatorname{Pf}\theta_0|^{-1}` is corpus-sourced, so rule 7 is satisfied.

## Findings

**F1 — major — payload POST 3573–3579 (proposal §2, claim 5).**
*Finding.* The payload asserts that "the constant-block facts that `J_1`, `J_3`, `J_4` commute with `ad_1` and that only `c=0` among `J_1+c\,ad_1` has half-line spectral projections mapping fields at `x^2=0` to such fields hold automatically" in the dressed calculus, on the ground that the cut, slice coordinate and slice tuple are functions of the one commuting tuple `J^Y`.
*Reason.* `ad_1` is not a function of `J^Y`; it is a differential operator, and the single-tuple argument covers multiplication operators only. Computed above, `[J'_μ,ad^X_1]=-iθ_0^{αβ}(∂_ασ^μ)(∂_βσ^1)`, which is `O(ε)·∂(θ_0b)` and generically nonzero at first order (it vanishes only at `ε=0`, where `[J_μ,ad_ν]=iΘ^{μν}` gives `iΘ^{11}=iΘ^{31}=iΘ^{41}=0`, appH L4319/L4324). The same failure occurs with `ad^Y_1=iθ_0^{1β}∂_β`. The "only `c=0`" characterisation also fails to transfer: `J'_1+c\,ad^X_1` acts on the slice-normal mode `e^{ik_2y^2}` as multiplication by `σ^1(y)-ck_2(θ_0^{12}+εθ_0^{α2}∂_α(θ_0b)^1)`, whose half-line spectral sets are not half-lines in `y^2` and whose mapping property for fields on the graph is not established. Claim 5 ("established; single-tuple functional calculus") is therefore over-classified.
*Required action.* Restrict the sentence to what is derived (corrected snippet 1). The construction does not need the `ad_1` facts; if the researcher wants to record the first-order correction to the constant-block commutation, that is a new statement needing its own verification — my computation is evidence for why the present sentence fails, not a manuscript sentence.

**F2 — major — payload POST 3607–3613 (proposal §6, claim 10).**
*Finding.* "the centre is the normal electric flux through the relabelled boundary with the dressed derivative" is asserted without the corpus's qualification and without the intermediate description, and claim 10 classifies it "established to first order (derived)".
*Reason.* The record transported is appH L3001–3003: "the subalgebra commuting with every `G_ε(λ)` is generated by … Its centre is generated by the momenta smeared in the closure of the projection of that range onto `V`. At the constant block, with `V` the range of `1_R(J)`, the centre is generated by the `E(1_R∂ψ)`, which are **formally, modulo the generators with `ψ` vanishing on `∂R`**, the normal electric flux through `∂R`". No computation of the closure of the range of the *dressed* derivative, and no integration by parts on the graph with the variable-coefficient first-order operator `iθ_0^{αβ}∂_ασ^μ∂_β`, is supplied; the ingredient is a transport of a formal constant-block identification. Check C4a verifies only the gauge-generator commutator, not the centre. A terminology collision compounds this: appH L3003 names the flux centre "the electric centre named in Section~\ref{sec:status-B}", while the next payload sentence fences "the electric centre of the connection sector", so the two read as contradictory unless the fenced object is marked as the one on the noncommuting coordinate matrices without the dressing.
*Required action.* Restore the qualification and the intermediate description (corrected snippet 2), and re-classify claim 10 as "established to first order by transport of the constant-block record; the flux identification is formal, as at the constant block".

**F3 — major — payload POST 3558–3561 and 3580–3591 (proposal §2, §3).**
*Finding.* The slice, cut and transport statements carry no regularity hypothesis on the background profile `b`, while the corpus class for the first-order symbol is square-integrable `A` (appH L2266, L2649–2650).
*Reason.* Three separate needs: the implicit-function-theorem graph needs `σ²` differentiable in `y` with `∂σ²/∂y²≠0`, hence `b` at least `C^1` (an `L^2` profile has no pointwise zero set); the *uniform* layer of width `ε|θ_0b|` needs `‖θ_0b‖_∞<∞` (the pointwise containment `d(y)≤ε|ζ(y)|` holds without it, but `{d≤ε|ζ(y)|}` is then unbounded); the transport derivation needs the relabelling to be a diffeomorphism with a Jacobian. Proposal §3 states "For smooth `φ,ψ` and smooth profiles" for the transport formula, but no hypothesis reaches the payload text. The corpus records such hypotheses explicitly where it needs them (appH L2301–2302: "such that the symbol `s^μ` of `Y'^μ` in the Weyl calculus of `Y` is smooth with polynomially bounded derivatives"), and checks D1/D2 use smooth profiles.
*Required action.* State the hypothesis in the payload (corrected snippet 3) and use the sup norm in (ii). The researcher may choose the weakest hypothesis they will verify; "smooth" matches the checks and §3.

**F4 — minor — payload POST 3614–3618 (proposal §7, claim 11).**
The gloss "an artifact of comparing the cut of `X` with the slice of the constant block" narrows the corpus record, which has a second clause the dressed construction also replaces: appH L2918, "By (i) the fibres of `J^X_2` give no such slice either". The dressed slice is the zero set of `σ²(J^Y)`, neither `Π` nor the fibres of `J^X_2`. *Action:* name both objects (snippet 4). The substance — that the cut and the slice are functions of one commuting tuple and commute exactly for every profile — is correct and I verified it.

**F5 — minor — proposal §4.** "the constant-block trace record of ch06 L130" is the wrong file: ch06 contains no such record (L118–202 read in full; grep for `Pf|isometr|trace` in ch06 returns nothing). The record is appH L128–132 (`Tr W_Θ(f)W_Θ(g)=(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\!\int fg`) and ch03 L480–491. *Action:* fix the pointer in the proposal record; no manuscript change (the payload cites no line).

**F6 — minor — proposal §3 and "Verification scripts".** "the finite differences agree … to `8.8×10^{-7}` … at two resolutions" and "D2b residual 8.8e-7" quote only the coarse resolution: the re-run gives 8.79e-7 at N=1001 and **1.10e-6** at N=2001 (formula 0.284743), with the two finite differences agreeing to 2.21e-7. The check's own thresholds are far looser (`r2 < 0.02·|formula| ≈ 5.7e-3`). *Action:* restate as "the two resolutions agree to 2.2e-7 and each is within 1.1e-6 of the boundary integral".

**F7 — minor — proposal §3.** "(the profile variation `∂ζ` enters the region only at `O(ε²)`, hence the second derivative)" is not the mechanism: the `∇·ζ` term enters at `O(ε)` and cancels against `-ε∫ζ·∇w` through the product rule (my derivation above). The formula is exact at `ε=0`; the stated reason is not. *Action:* correct the derivation sentence in the proposal record; the payload carries only the formula, which is correct, and claim 7's classification ("derivation, not separately run numerically") is right — I confirm the variable-profile case by derivation.

**F8 — minor — proposal "Stale passages elsewhere"; §8.** The recorded-staleness list is incomplete. Three further passages become scope-ambiguous after integration (none contradicted; all are scoped records): (a) ch06 L162–164, "The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed" — "such backgrounds" includes the Darboux class, so the proposal's assertion that it "remains accurate as scoped" is at best arguable and should be recorded as ambiguous alongside L165–170; (b) appH L2296, the Darboux paragraph's closing not-do list, names "the canonical momenta and the state of the Gaussian action about `X`"; (c) appH L4392–4396 (Problem B, "Nonconstant backgrounds"), "The joint calculus, and with it `\mathcal A^J_D`, then needs further data, such as a constant-`Θ` canonical pair … and it is not constructed here" — the Darboux construction supplies such a pair by input selection and constructs the algebra. *Action:* add the three to the recorded list with their scope qualifiers. The deferral of the optional ch06 edit is **sound**: the passage is shared with the serial sibling edge, the anchor is unique in live bytes (ch06 L169–170; the appH L9883 occurrence lacks "spectral", verified), and applying it would trigger protocol 3(c) at integration.

**F9 — minor — payload POST 3601–3606 (proposal §5, claim 9).** The state/cut split is asserted without the corpus's differentiability input: appH L2909 conditions on "covariances `C_ε` differentiable in `ε`" and L2913 on differentiability at `C_0`; parallel paragraphs record differentiability as an input (L2500, L2566, L2622). *Action:* add "for covariances differentiable in `ε`". Claim 9's "conditional" classification is otherwise correct, and the refusal to identify the state with the dynamically prepared one is correct and honoured.

**F10 — trivial.** (i) `make_payload_325_r1.py` docstring says "the 8-fold-occurring one-line paragraph stem"; the live count is 9 (the assertion is `n_stem>1`, and the proposal states 9 correctly). (ii) "all 23 passage checks `found 1`" — 22 report `found 1`; the frontier check reports 18. (iii) payload POST 3572 "moves the graph by a gradient term": `(θ_0∂λ)_2` is a single directional derivative, not a gradient on `Π`; appH L2925 says only "such a graph, with `γ=-(θ_0∂G)^2`". (iv) Proposal §Target/Dependencies says the package addresses requires_symbol (2) "the first-order tuple of items 212-215 and 227"; items 213–215 (tangency, third term) are not addressed — only 212 and 227 (the latter as a control).

**Conflation guard and fencing — verified honoured.** The item-196 cut half is consumed, not re-attempted (the payload uses `1_{σ^{-1}(R)}(J^Y)` as accepted item-196(iii) data). The sibling edge's avenues (electric centre of the connection sector, gauge-invariant subalgebra on the noncommuting background) are fenced in the payload and in §6, and the two edges are not merged. The standing caveat is respected: nothing in the payload closes Problem A or sub-problem 1, and the Missing-step paragraph carrying the caveat sits immediately below the insertion.

**The six must-not-be-asserted items — none violated**, subject to F4 (the `b_2≠0` gloss) and F2 (the centre terminology). No status, priority or completion label is changed or proposed; Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. Spacetime and the metric remain emergent; nothing in the package makes the metric fundamental.

## Scope of what is established

**Established (derived, within the stated class).** The star-product convention and the load-bearing sign `c_2=-1/8`, pinned against appH L2290/L2463/L2474–2477 and re-derived independently; the slice graph of first-order height `-ε(θ_0b)_2` by the implicit function theorem, with the gauge orbit moving it and `F=dA` invariant; the exact boundary-layer containment of the cut difference; the transport formula at `ε=0` for smooth profiles (derived here, including the Jacobian cancellation the proposal's sketch omits); the tilt identity and the exact density-rescaling equivalence of the lifted symplectic form; the commutation of the dressed cut and slice coordinate as functions of one commuting tuple, for every profile; the gauge-generator identity `iθ_0^{αβ}∂_ασ^μ∂_β` exact for `deg σ≤2`.

**Conditional.** The lifted state (restriction of the Gaussian kernel `Q_X`, Gaussian order, differentiability input, selection an input); the momentum lift (kinematic CCR data; the tilt is not absorbable by an intrinsic slice redefinition).

**Transported, not derived.** The centre: the constant-block Gauss-law centre construction with the dressed derivative and the relabelled boundary substituted; the flux identification is formal in the corpus record and remains formal here.

**Open.** The general non-Darboux background (the gating gap: appH L4394–4396 names the further data, a constant-`Θ` canonical pair of the rank-4 kind, which is not in the corpus); orders beyond the first; the dynamical state identification; the `\mathcal R_b`/Moyal cover lift; the derivation of the selection; the Lorentzian form; the sibling edge; sub-problem 2.

**Classification.** PROGRAMME-CONDITIONAL, as the ledger records. This is a bounded positive construction, **not** a closure: sub-problem 1 remains open in general, and the frontier edge's named symbol (a version of the construction on nonconstant backgrounds) is not met. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

**Milestone (independent assessment, not inherited).** No trigger fires. Trigger 1 was considered and does not fire: the derivation is class-bounded (Darboux/Hilbert–Schmidt, first order, Euclidean, selection an input) and does not derive the target, the algebra on nonconstant backgrounds in general; the package supplies derivation-grade data for the named missing step, not satisfaction of it. That is the recorded treatment of items 196, 212, 227 and 231 and of package 324, and the 2026-10-14 directive excludes bounded results from `BREAKTHROUGH`. Triggers 2–5 do not apply (no new no-go; no merged claim found wrong; no label change; no structural change). Two of the three required revisions are wording/scope corrections, which further rules out a breakthrough flag. If a later package derives the construction beyond the Darboux class or beyond first order, trigger 1 should be revisited.

**Relaxations that could still favour the derivation, ranked as I judge them (leads for the loop, not originated here).**
1. **Widen the profile class** — re-state the construction for the corpus's square-integrable `A` class, or record the smooth/bounded hypothesis precisely (F3). Cheapest, and it decides whether the present result is inside or outside the accepted Darboux class.
2. **Orders beyond the first** in the background gradient (higher-order slice graph, momentum tilt, state split, Moyal series beyond the leading remainder) — a direct continuation of the same construction.
3. **Derivation of the selection** (`h`, `S_h`) from the matrix theory (appH L2295), removing the package's main input; within-core.
4. **General non-Darboux backgrounds** via a constant-`Θ` canonical pair (appH L4394–4396) — the gating gap and the highest-impact relaxation, but no corpus data exists for it.
5. **Dynamical state identification** (restricted Gaussian state versus the state prepared by the background dynamics) — needed before the algebra can feed the modular/entropy chains.
6. **The `\mathcal R_b`/Moyal cover lift** for replica data on the dressed cut (appH L2926) — needed for the replica/entropy line, not for the algebra.
7. **The sibling edge** (electric centre, gauge-invariant subalgebra on the noncommuting background) — serial, shares passages.

## Recommended disposition

**Revise; do not integrate the payload as written.** The mathematics of the slice, cut, momenta and state ingredients is sound and the verification pack is reproducible and honest about its bounds. Apply corrected snippets 1–3 (and 4), re-run the generator and the out-of-repo certificate on the corrected payload (the hashes will change), then return for a bare `ACCEPT`. The optional ch06 edit stays deferred to the sibling chain; add the three passages of F8 to the recorded staleness list.

## Corrected snippet

All four snippets import only corpus statements or hypotheses already present in the proposal; no new physics and no new assumption is introduced beyond the regularity hypothesis in snippet 3, which the researcher must choose and verify.

**1 (F1) — replace payload POST 3573–3579**

```latex
Because the cut, the slice coordinate and the slice
tuple are functions of the one commuting tuple \(J^Y\), their spectral
projections commute and the fibre of the cut over the slice is well
defined.
```

**2 (F2) — replace payload POST 3609–3611**

```latex
for symbols of degree at most \(2\); the centre of the subalgebra
commuting with it is the momenta smeared in the closure of the
projection of the range of the dressed derivative onto the relabelled
cut, which at the constant block is, formally modulo the generators that
vanish on the boundary, the normal electric flux through the relabelled
boundary, and is carried along as at the constant block.
```

**3 (F3) — replace payload POST 3558–3561, and POST 3582–3583**

```latex
For coordinate matrices within Hilbert--Schmidt distance of a Darboux
tuple, with the positive-definite form \(h\) and its selection taken as
inputs and the background profile \(b\) smooth, the Presentation-A
algebra of Definition~\ref{def:rhoD} is constructed on nonconstant
backgrounds at first order in the background gradient.
```

```latex
difference from \(1_R(J^Y)\) is supported within distance
\(\epsilon\lVert\theta_0 b\rVert_\infty\) of \(\partial R\), and the derivative
```

(If "smooth" is judged too strong, the weakest hypothesis that supports all three statements is `b` of class `C^1` with `‖θ_0b‖_∞<∞`; that choice is the researcher's and must be checked.)

**4 (F4) — replace payload POST 3614–3618**

```latex
The support obstruction for \(b_2\neq0\) recorded in the paragraph on
the slice, the momenta and the state on the range of \(P_\omega\) concerns
the cut of \(X\) and the slice of the constant block and the fibres of
\(J^X_2\): within the dressed tuple the cut and the slice are functions of
one commuting tuple and commute exactly, for every background profile.
```