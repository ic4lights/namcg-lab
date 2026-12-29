VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: AUTHOR-DECISION | PROGRESS: first | OPEN: 0/4

## Verdict

The obligation decomposition (Result 1) and the five obstruction legs are sound and I re-derived every one of them independently; the package proposes no payload, no label change and no non-emergent option, but its hypothesis class (H1)–(H3) is not the hypothesis set the legs actually use, its conclusion sentence overstates in two places, and its "inconsistency" characterisation overreads a recorded underdetermination — all closable by wording with no new mathematics.

## Source reading

**Digest + targeted reads.** This is the accepted substitute for a literal full scan, **not** a literal full scan. I did not re-hash all 30 `chapters/**/*.tex` files against a manifest and I did not read every file in the manifest; I therefore make no full-scan claim. The protocol-3(a) literal full scan debt remains **UNDISCHARGED**, re-pinned to ordinal 230 (last literal full scan ordinal 222 / gk310; `reports/graph/frontier.yaml` L35 `next_full_scan_ordinals_post329: [230]`; `reports/ledger.md` records it three items old). I do not claim to have discharged it.

What I did read, live against the working tree (not `HEAD`, per the author directive on uncommitted manuscript changes):

- `chapters/appH-microscopic-proofs.tex`: L15–24 (Problem A ledger label), L122–260 (the Weyl-data, coboundary-dichotomy, pullback-selection, chart-blindness, scalarity-dichotomy, rank-4 stationary point, Weyl-pairs, trace/closedness, local constant-Θ form and per-order-vanishing passages), L664–679 (the incompatibility-locus paragraph, in full), L3163–3192 (overall tree-level sign paragraph), L8155–8177 (`sec:status-D` selection underdetermination and commutator-type lift), L10673–10675 (kinetic-sign no-go and named completion class), L3516–3548 (Missing step, routes (a)/(b), and the Problem B section boundary).
- `chapters/ch03-matrix-action.tex`: L99–115, L142–157, L158–173, L182–186, L188–221, L230–244, L255–278, L280–287, L295–305, L307–319, L325–343, L350–359, L361–380.
- `chapters/ch17-agenda.tex`: L385–409 (Problem A item), L710–739 (`sec:ch17-done`).
- `chapters/ch10-lorentz-locking.tex`: L1–160 (the Goldstone/connection content the package cites).
- Tree-wide contradiction greps over all 30 chapter files for `route~(a)`, `route-(a)`, `Presentation-A carrier`, `carrier`, `S_matter`, `eaten|Goldstone`, confirming the carrier clause exists at exactly one site (appH L3521) and that no passage would be made stale.
- `MILESTONE.md` (full), `reports/ledger.md` L9745–9780 and L9834–9896, `reports/graph/frontier.yaml` L1–40, L1790–1800, L2110–2135, `reports/graph/a-closure-audit-20261227.md` (full), `reports/sme-scout-20261228-1500.md` L117, `proposals/302-a-route-a-dictionary-scoping/review-r3.md` (head), `proposals/319-route-a-assumption-dictionary/core-register-319.md` (full).

No file was unreadable. `bib/namcg.bib` contains both `Kontsevich2003formality` and `Chatzistavrakidis2011`.

## Claim under review

**Target: Problem A.** Verbatim from the problem-ledger appendix, appH L16: *"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved."* — `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

Route (a) as approved (A-302-2 carrier clause, appH L3518–3523) demands that a derivation of `ass:dictionary` from `eq:Smatrix` specify the Hilbert space, the Weyl map, the continuum limit and the error at each order in Θ, **and** supply the Presentation-A carrier — the origin in the matrix model of Φ^I{}_A — with its left action in `eq:Dmu-Phi`.

The package claims four results: (1) route (a) decomposes into exactly five obligations O1–O5, and the corpus supplies O1/O2/O4 only in two named classes and O3 only kinematically; (2) an **established bounded negation** of O5 under hypothesis class (H1)–(H3) via legs (i)–(v); (3) a structural finding that route (a) as approved demands structure the manuscript records as Presentation-B input/unspecified; (4) no closure. It recommends adopting delta (record the negation) and continuing gamma (route (b) primary), holding alpha as the only genuine route to full route (a), and not authorising beta alone.

## Checks performed

**Reproduction pack — re-run first, clean.** `python -I check_319.py` in the proposal folder: **45/45 PASS, TOTAL FAILURES: 0, EXIT=0**, reproducing the reported pack exactly. This covers 25 labels defined exactly once; anchor uniqueness (`\paragraph{Missing step.}` ×9, `(a)~a derivation of Assumption` ×1, `problems without it.` ×1, `\section{Problem B: replica Ward identity}` ×1); 10 quoted phrases unique in their file; appH line 16 = the Problem A status line; and the appH byte pin sha256 `5be30a0035bd9fbe…` / 1,797,401 bytes / CRLF 10792 / bare LF 0 / no BOM, which matches the live working tree (appH is dirty; the pin is against the working tree, as required). The round-2 anchor the package names (after `problems without it.`, appH L3546; before `\section{Problem B: replica Ward identity}`, appH L3548) exists and is unique.

**Shared tooling.** `payload_kit.py selftest` and the `cert` step are **not applicable**: this package ships no generator, no payload and no spliced file (0 LaTeX bytes proposed), so the kit's splice/certificate path is vacuous. The mechanics that do apply — anchor uniqueness and byte pin — were checked by `check_319.py`. No new or changed BibTeX entry, so `citecheck.py` is not applicable. No payload, so the right-margin compile check is not applicable this round; it will be owed for the round-2 recording paragraph.

**Independent re-derivation of the central obstruction (legs (i)–(v)).** I re-derived all five from the printed equations rather than accepting the package's characterisation:

- Printing `eq:dictionary` with `eq:Dmu-Phi` in matrix labels gives the symbol `iΘ_{kl}∂_l f + C_k f` with `C_k = Θ_{kl}A^l`. The recorded exact commutator identity `[X_k, Q_{α,n}(f)] = iQ_{α,n}(Θ_{kl}∂_l f)` (appH L214) has **no multiplication part and zero remainder**. Hence on ∂-annihilated fields the printed side asserts `C_kΦ` while the commutator vanishes. Leg (i): **correct**.
- Leg (ii): `[X_k, Φ_1Φ_2] = [X_k,Φ_1]Φ_2 + Φ_1[X_k,Φ_2]` exactly (commutators are derivations of the matrix product). Matching at product level therefore forces `L_k: Φ ↦ C_kΦ` to be a derivation, whose defect is `L_k(Φ_1Φ_2) − L_k(Φ_1)Φ_2 − Φ_1L_k(Φ_2) = −Φ_1C_kΦ_2`. Setting `Φ_1 = Φ_₂ = 𝕀` gives `L_k(𝕀) = C_k`, so the defect vanishes for all `Φ_1,Φ_2` **iff** `C_k = 0`. Leg (ii): **correct, re-derived**.
- Leg (iii): `C_k = Θ_{kl}A^l = 0` for all `k` with `Θ^sharp` invertible forces `A = 0`; `PfΘ = ℓ²(x₂²+x₃²) = ℓ²r² ≠ 0` on Ω (appH L182). **Correct.**
- Leg (iv): the central sector `A^l = a^l𝕀` is invisible to commutators while the printed term is `φΘ_{kl}a^l𝕀`. **Correct**; it is the sharpest instance of (i), not an independent leg.
- Leg (v): `Σ_k C_k^†C_k = Σ_{l,m} A^{l†}(Θ^TΘ)_{lm}A^m = ℓ²r² Σ_l A^{l†}A^l` using `Θ(v)^TΘ(v) = ℓ²(v₂²+v₃²)𝟙`. The defect is therefore `ℓ`- and `r`-independent, so it survives `r ≫ ℓ`. **Correct, re-derived.**

**Corpus citations.** Every appH, ch03, ch10 and ch17 line citation in the package and in `core-register-319.md` was checked against the live file; all quoted strings are verbatim, including `it is the additional structure that Presentation B puts in by hand so that a vierbein can exist` (ch03 L301–305), `The existence of such a map is enough for now` (ch03 L186), `This definition adds no fundamental metric` (ch03), `available to be eaten by a connection, as in Chapter~10` (ch03 L284–286), `Definition~\ref{def:matrix-coords} allows \Theta^{\mu\nu} to be an operator` (appH L182), `a symbolic placeholder that has never been specified` (appH L8158), `every p-th star term carries at least one derivative on each factor` (appH L8164), `constrained but underdetermined as datum` (appH L8166), `a Poisson-dressing identification, not a consequence of Equation eq:Smatrix` (appH L8168), and the appH L674 scope clause `unitality and product preservation of the realization on matrix-valued fields`.

**Ledger citations — a retraction in the researcher's favour.** I initially suspected every ledger cite was off by ~4 lines. That suspicion was **my own tooling artifact and is wrong**: `open(..., encoding='utf-8')` in Python text mode applies universal-newline translation, and `reports/ledger.md` contains 4 lone CR characters (CRLF count 0, lone CR 4, at byte offsets 239278/487516/684912/732712), which text mode converts into extra line breaks and inflates every later line number by 4. Byte-accurate verification (counting `\n` before each probe offset) confirms the package's cites are **exactly correct**: L9750 (`## AUTHOR DECISION on 302`), L9751 (`A-302-1: R0 adopted now…`), L9752 (`A-302-2: yes…`), L9761–9763 (the A-303-1 decision block), L9762 (the revisit clause `Revisit only if a package finds a core coupling of the vacuum frame to Theta-bar`), L9772 (item 218's `(1) A-302-2 (author decision on 302)`), L9834–9892 (items 227–229). **The researcher must not "correct" these.**

**Overlap check against prior route-(a) work.** `proposals/302-a-route-a-dictionary-scoping` was already a route-(a) fundamentality/scoping pass (r3 `ACCEPT | M5 | AUTHOR-DECISION`, not integrated) that minted A-302-1/2/3 and the `A.route-a.*` frontier edges. I grepped 302's files for `Hilbert space|Weyl map|continuum limit|carrier|O1|O5|left action`: essentially one hit, so 302 contains **no** O1–O5 decomposition. Result 1 of 319 is therefore additive, not duplicative.

**Emergence and label audit.** No status, priority or completion label is added, removed or changed ("Status-label recommendation: None"); no closure is claimed (Result 4, and the package's "what must NOT be asserted" list); all four options alpha/beta/gamma/delta keep spacetime and the metric emergent (C1–C7 preserved); `core-register-319.md` flags no candidate-for-redaction. Nothing here makes spacetime or the metric fundamental, so no REJECT trigger applies.

## Findings

**F1 — major. Hypothesis class (H1)–(H3) is not the hypothesis set the legs use.**
Location: `proposal-r1.md` L162–173 (and inherited by `core-register-319.md` rows 3 and 9).
Three defects, all in the same place:
(a) H1 says "a unital symbol map Q preserving products **up to the recorded star corrections**". The integrated paragraph the legs are drawn from states its hypothesis as "**unitality and product preservation** of the realization on matrix-valued fields" (appH L674), and adds that "a relaxation that forfeits the product-level matching content of Assumption~\ref{ass:dictionary} because Equation~\eqref{eq:Smicro} is built from products". The defect identity in leg (ii) is an identity of *matrix* products and yields `C_k = 0` only under exact product preservation; under the weaker H1 the symbol-level defect acquires correction terms and the displayed identity no longer forces `C_k = 0`. The package's own "What is NOT excluded" item 1 (L215–217) states the stronger requirement, so H1 contradicts the package's own exclusion list.
(b) H3 is a malformed disjunction. Its first two members are mathematical hypotheses (exact zero-remainder identity; the embedding-ansatz class); its third — "or any remainder that could carry a multiplication part is unspecified (nothing integrated supplies one)" — is a **corpus-absence clause**, not a hypothesis. Under that disjunct the conclusion degrades from "established negation" to "not supplied by anything in the integrated corpus". The headline "Established bounded negation" (L282) does not distinguish the two conclusion types.
(c) The class omits the nondegeneracy that legs (iii) and (v) require. `PfΘ ≠ 0` is a property of the rank-4 background, not of (H1)–(H3). appH L674(v) explicitly records the escape: "for a rank-\(2\) bivector of the fuzzy-sphere type embedded in four coordinates the kernel of \(\Theta^{\sharp}\) is two-dimensional at the nonzero orbit points, and the kernel-valued connections have zero defect, so the full failure at rank \(4\) is a **nondegeneracy statement**". A degenerate-Θ background satisfying (H1)–(H3) is therefore *not* covered, and the package never says so.

Required action: restate the class as four hypotheses — (H1) exact unital product preservation, with star-type remainders admitted only in the derivative-per-factor form recorded at appH L8164 (which carries no zeroth-order multiplication part); (H2) as in F2; (H3a)/(H3b) mathematical remainders versus (H3c) the corpus-absence clause, with the conclusion type stated separately for (H3c); and (H4) `PfΘ ≠ 0` on the class, with the appH L674(v) rank-2 zero-defect subclass named as outside the negation. Corrected wording in the snippet below.

**F2 — major. H2's quantifier does not match the assumption being negated, and the closing step is not stated.**
Location: `proposal-r1.md` L168–169.
`ass:dictionary` is **existential** ("There exists a slowly varying field … such that …"), while H2 assumes "the slowly varying matrix-valued field class of `ass:dictionary` **in full**". A negation obtained under a universal/class hypothesis does not by itself cover the existential reading, and the package does not say which reading it negates. The gap is closable from material already in the manuscript, but the package does not make the step: unitality puts `𝕀` in the class, and leg (ii) evaluated at `Φ_1 = Φ_₂ = 𝕀` gives `C_k = 0` directly, with no invertibility argument needed; product-level consumption is what forces the dictionary onto a class rather than a single field (appH L670(ii)).
Required action: state that the negation covers the **product-level consumption reading** that `eq:Smicro` and `eq:gauge-eom` force, that unitality supplies `𝕀` in the class, and that a single-field reading not closed under products is excluded by the consumption requirement rather than by the algebra. No new mathematics; see the snippet.

**F3 — major. "The origin half has no candidate" is contradicted by the package's own text.**
Location: `proposal-r1.md` L203–204; `core-register-319.md` rows 4 and 9.
L203 asserts "the origin half has **no candidate**", while L221–222 of the same package lists as *not excluded* "A specified matter sector with a matrix origin for A and Phi (the `ass:frame-lock` Goldstone-eaten mechanism, ch03 L280-287 and ch10)", and `core-register-319.md` row 4 calls `S_matter` "the **only candidate home** of the carrier field in Presentation A". The accurate statement is that no candidate is *specified*: `S_matter` is a placeholder never specified (appH L8158), and the only named mechanism is itself Presentation-B input (`ass:frame-lock`; ch03 L301–305).
Required action: replace "has no candidate" with "has no candidate specified in the integrated corpus" in both the proposal and the register rows.

**F4 — major. "The inconsistency is in the route structure" overstates a recorded underdetermination.**
Location: `proposal-r1.md` L32–38 (Result 3, headed "**Established** structural finding"), L133, L285–286; `core-register-319.md` Flags block L32–39.
No contradiction is exhibited. The cited records are: `S_matter` unspecified (appH L8158); the selection "constrained but **underdetermined as datum**", with "closing the selection would require an explicit `S_matter` or lift" (appH L8165–8166); the commutator-type lift "a Poisson-dressing identification, not a consequence of `eq:Smatrix`" (appH L8168); and the full derivation "not supplied in full in the source notes" (ch03 L353–357). A derivation *target* may legitimately demand output the corpus does not yet contain; that is a gap, not a mutual inconsistency. The package hedges at L285–286 ("the author's to adopt or reject"), but the abstract states it flatly under an "Established" heading, and Result 3 is the package's headline for the author.
Required action: reword to "structural gap / underdetermination in the route structure" in the abstract, at L133 and L285–286, and in the register Flags block; keep the characterisation "inconsistency" explicitly as the author's optional label, not as the package's established finding.

**m1 — minor. `S_matter` cite is indirect.**
`proposal-r1.md` L204 and `core-register-319.md` row 4 cite ch03 L182–186 for "`S_matter` unspecified". ch03 L182–186 supports only "The existence of such a map is enough for now." The direct source is appH L8158 ("a symbolic placeholder that has never been specified"). Add it.

**m2 — minor. Per-class leg applicability is blurred.**
The constant-Θ leg of the obstruction is recorded at appH L8168–8169 *inside the embedding-ansatz class* (ansatz taken as input), although appH L674 notes the rank-4 recovery is "without the embedding ansatz" and appH L164–165 records that for the constant-Θ class the corpus does not identify the induced connection with the `eq:Smicro` connection. The O5 row's single "OBSTRUCTED / UNFORMULABLE" verdict should say which legs apply in which class, so that "unattainable in every class where O1–O4 are supplied" is not read as one uniform theorem.

**m3 — minor. No cross-reference to the prior route-(a) package or its frontier edges.**
The package cites A-302-1/2/3 but never cites `proposals/302-a-route-a-dictionary-scoping`, its `review-r3.md`, or the `A.route-a.*` edges minted from it (`A.route-a-exits-of-kinetic-sign-no-go`, whose `post302_note` at frontier L2132 records "scoping pass delivered by proposal 302 … Remaining exits are carried as the `A.route-a.*` edges"; and `A.route-a.core-ebar-Thetabar-coupling-via-Phi`, which is essentially option alpha and whose author gate is now discharged). The author deciding among alpha/beta/gamma/delta should be told that gamma **is** the already-adopted A-302-1 R0 and that alpha **is** substantially the existing gated edge. Add one paragraph stating the relationship and what is new relative to 302 (the O1–O5 decomposition and the class-level negation; 302 contained neither).

**m4 — minor. "Exactly five obligations" omits the assumption's own second clause.**
The Missing step's route (a) is "a derivation of **Assumption `ass:dictionary`**", whose second clause is the kinetic-sign matching. The package treats that in §4 rather than as an obligation, so "exactly five" should read "five named supplies, plus the assumption's own kinetic-sign clause treated in §4".

**m5 — minor. Register inherits the F1/F3 wording.**
`core-register-319.md` row 3 ("Presentation-A origin obstructed in every supplied class") and row 9 ("origin half has no candidate") must be updated together with F1/F3 so the register and the proposal do not diverge.

**Retracted finding.** My preliminary note that the ledger cites were off by ~4 lines is withdrawn (see Checks performed); the cites are correct and must not be changed.

## Scope of what is established

**DERIVED and independently verified by me.** The five obstruction legs (i)–(v) as algebraic statements at the noncentral rank-4 background and on the exact quadratic-symbol identity, under unitality and exact product preservation and `PfΘ ≠ 0`. I re-derived each from `eq:dictionary`, `eq:Dmu-Phi` and the recorded commutator identity; all hold. The corpus-supply verdicts in the O1–O5 table are accurate corpus facts, each with its recorded scope clause. The anchors, label uniqueness and byte pin are verified.

**CONDITIONAL (not established outright).** The class-level negation of O5. It is a theorem only under (H1) exact unital product preservation + (H3a)/(H3b) exact or derivative-type remainder + (H4) nondegeneracy. Under (H3c) — unspecified remainder — it is a **corpus-absence claim**, not a theorem, and the package must say so. It does **not** extend to degenerate-Θ backgrounds (appH L674(v) rank-2 zero-defect subclass) or to non-unital / non-product-preserving realizations, the latter forfeiting the matching content `eq:Smicro` requires.

**NOT ESTABLISHED / OPEN.** The origin half of the carrier clause: no candidate is *specified*, but the `ass:frame-lock` mechanism is a live, unexcluded candidate. `ass:dictionary`'s kinetic-sign clause is untouched by this package. O3 remains only kinematically supplied. Problem A stays **OPEN**, priority **CRITICAL PATH for the matrix-derived label**, completion **PROGRAMME CONDITIONAL**; the original target is not met, and no label changes.

**Open avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; I name these from corpus sources and do not originate them):

1. **R1 / alpha — specify the matter sector** so that Φ^I{}_A and its action have a matrix origin. The only relaxation addressing *both* halves of the carrier clause without weakening the dictionary. Highest cost, highest value. Substantially the existing frontier edge `A.route-a.core-ebar-Thetabar-coupling-via-Phi`; would trigger the A-303-1 revisit clause (ledger L9762) only if it also finds a core coupling of the vacuum frame to Θ̄. Enters the D/D1 selection underdetermination (appH L8165–8166).
2. **Gamma — complete route (b)** (the already-adopted A-302-1 R0 strategy: re-derive the critical-path chains without invoking the dictionary, sub-problems R-b1/R-b2/R-b3). This is the only route the negation does not touch at all, and it carries the whole live ranked frontier queue (frontier `next_1`–`next_10` are all chain-4 Problem A edges, mostly ω-ε / route (b)).
3. **A degenerate-Θ background.** The one hypothesis a within-core route could relax *from inside the negation's own logic*: appH L674(v) records that rank-2 kernel-valued connections have zero defect, so (H4) is the load-bearing hypothesis for legs (iii) and (v). Whether any supplied class offers O1–O4 on a degenerate bivector is unexamined by this package.
4. **R2 / beta — adjoint re-reading.** Removes legs (i)–(v) for the action but leaves the embedding ansatz as input and does not supply the origin of Φ; the carrier clause remains unmet. Not recommended alone.
5. **R3 — relax unitality/product preservation.** Weakest; forfeits the matching content (appH L674). Not recommended.
6. **R4 — ungauged restriction `A = 0`.** Scope reduction only; adds nothing, since the ungauged dictionary is already supplied exactly on the rank-4 Weyl algebra (appH L242–250).

## Recommended disposition

**Revise, then return to the author.** Do not integrate as-is. The mathematics is sound and I verified it independently; the defects are confined to the hypothesis-class statement and two overclaiming sentences, and every correction needs no new physics and no new assumption. The originator should apply F1–F4 (plus m1–m5) in a round-2 revision; the round-2 recording paragraph should then be re-anchored and re-pinned, since the anchors are verified unique only at the current tree state.

On flags and milestone:

- **MILESTONE: none.** Trigger 5 does not fire: the package proposes no structural change and no scope change — it recommends delta (record) and gamma (already adopted) and *holds* alpha. Trigger 2 does not fire: the underlying no-gos (appH L670–674, L8168–8169) are already integrated and the package claims "no new computation"; a synthesis of integrated no-gos with an explicit hypothesis class falls under MILESTONE.md's routine "restatements with sharper scope". Trigger 4 does not apply: no label is touched. The alpha/beta/gamma/delta choice is a "choice among materially different designs where the author's preference matters", which MILESTONE.md lists as a **stop condition (non-milestone)**. Note the contrast with proposal 302, which *was* M5 because it proposed actual core changes (R1c, `O-unify_vac`).
- **FLAGS: AUTHOR-DECISION.** Not for a label change (none is proposed) but because Result 3 is addressed to the author and asks for a structural choice on how route (a) proceeds, with option alpha gated against the open A-303-1 decision (ledger L9761–9763). The orchestrator should stop for the author. Two clarifications the author needs, which I draw from the standing directives rather than originating: (i) per the 2026-10-15 structural pre-approval, alpha does not require author sign-off merely for being *structural* — it keeps spacetime emergent and advances a critical-path target — so the only genuinely author-gated residue is the A-303-1 revisit trigger; (ii) gamma requires no new authorization, being the standing A-302-1 R0. If the orchestrator prefers to collect r2 before stopping, the flag can be re-issued at r2 with the corrections already applied.
- **No SME-CONSULT.** Every load-bearing question here is settleable from the repository itself; I verified the cited passages and re-derived the algebra. The one literature-adjacent item (Kontsevich formality at appH L170) is already integrated manuscript text and its bib key exists; the package adds no citation.
- **No BREAKTHROUGH.** This is a bounded scoping and negation synthesis of already-integrated results with no payload and no label change — expressly the kind of item the directive excludes.
- **No PRIOR-CLAIM-ERROR.** I found no wrong merged claim. My one preliminary suspicion (the ledger cites) was my own tooling error and is retracted above.

## Corrected snippet

No new physics and no new assumption is introduced below; each added element is a corpus-recorded fact, cited inline. This corrects the submitted claim's scoping only — it does not restate it as a different result.

Hypothesis class (replacing `proposal-r1.md` L162–173):

```
(H1) a unital symbol map Q preserving the product exactly on matrix-valued fields
     (unitality and product preservation, the hypothesis recorded at appH L674),
     realizing the dictionary as [X_k, Q(f)] <-> i Q(Theta_kl partial_l f + C_k f +
     corrections), C_k = Theta_kl A^l, with the printed left action eq:Dmu-Phi
     consumed at product level (eq:Smicro contains V(Phi^dagger Phi); eq:gauge-eom
     contains Phi(i D_mu Phi)^dagger-type products - appH L670(ii)). Star-type
     remainders are admitted only in the form recorded at appH L8164, where every
     p-th star term carries at least one derivative on each factor and so carries no
     zeroth-order multiplication part; a remainder supplying a multiplication part
     is outside (H1).
(H2) the dictionary is consumed at product level on the slowly varying matrix-valued
     field class of eq:Smicro and eq:gauge-eom, with the unit in the class.
     Assumption ass:dictionary is existential over fields; product-level consumption
     is what forces it onto a class rather than a single field (appH L670(ii)), and
     unitality places the unit in that class, so leg (ii) at Phi_1 = Phi_2 = I gives
     C_k = 0 directly.
(H3) one of:
     (H3a) the commutator identity is exact on the class (zero remainder) - the
           quadratic-symbol identity [X_k, Q(f)] = i Q(Theta_kl partial_l f), appH
           L214 and L242-250 - or the embedding-ansatz class appH L8168;
     (H3b) the remainder is derivative-type as in (H1); or
     (H3c) any remainder that could carry a multiplication part is unspecified.
     (H3c) is a corpus fact, not a hypothesis: under (H3c) the conclusion is "not
     supplied by anything in the integrated corpus", not an established negation.
(H4) Theta is nondegenerate on the class: Pf Theta != 0 (appH L674(iii)). Without
     (H4) legs (iii) and (v) do not apply; appH L674(v) records a zero-defect
     subclass (rank-2 bivectors with kernel-valued connections), so the negation is
     a nondegeneracy statement.
```

Conclusion sentence (replacing L201–206, first clause):

```
Conclusion (bounded negation). Under (H1), (H3a) or (H3b) and (H4), the left-action
half of the carrier clause O5 is unattainable in every class where O1-O4 are supplied
on a nondegenerate bivector: it is realizable only where A = 0. Under (H3c) the same
half is not supplied by anything in the integrated corpus. The origin half has no
candidate specified in the integrated corpus: S_matter is a symbolic placeholder that
has never been specified (appH L8158; ch03 L182-186 records only that the existence of
a Weyl map is "enough for now"), and the bifundamental field content is recorded as
Presentation-B by-hand structure (ch03 L301-305).
```

Result 3 characterisation (replacing L36–38):

```
No integrated derivation bridges these records with the carrier clause. The passages
are each current; the gap is in the route structure, not in any single paragraph: the
records state that the selection is "constrained but underdetermined as datum"
(appH L8166) and that closing it "would require an explicit S_matter or lift"
(appH L8165-8166), which is an underdetermination rather than a contradiction.
Whether to characterise this as a structural inconsistency is the author's to adopt
or reject. Resolving the gap is an author structural decision (options R1-R4 below).
```

Relevant paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\319-route-a-assumption-dictionary\proposal-r1.md`, `...\core-register-319.md`, `...\check_319.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch03-matrix-action.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml`, `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\302-a-route-a-dictionary-scoping\review-r3.md`.