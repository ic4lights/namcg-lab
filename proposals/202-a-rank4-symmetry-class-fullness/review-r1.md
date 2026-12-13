VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 1/1

## Verdict

The Lie-theoretic core is sound and I re-derived it independently with exact arithmetic, but the payload asserts the bounded fullness theorem as an established result while the proposal itself classifies it CONDITIONAL with the proof explicitly not completed — a rule-6 claim-classification mismatch that must be corrected before acceptance, together with a missing recorded scoping qualification.

## Source reading

**Digest + targeted reads.** `make_digest.py --check` printed `DIGEST CURRENT`, but per the standing memory note this is vacuous on the permanently-dirty tree (`dirty-chapters: yes`, expected — the author commits `chapters/` personally); all pins were therefore re-verified directly by hash. Protocol 3(a) full scan is **not due at ordinal 126** (discharged at 123 as the split-pass union; next due 128), so targeted reads suffice and I state that coverage honestly. Protocol 3(c) adjudicated from the payload bytes: the payload is a results paragraph and changes no definition, assumption, scope statement or status passage — **3(c) does not fire**.

Read in full: `proposal-r1.md` (16,050 B); `payload_src_r1.tex`; `make202_r1.py`; `verify202_r1.py`; `cert202_r1.py`; `test_pins_r1.py`; `splice-r1.txt`; `appH-spliced-r1.tex`. Manuscript coverage ranges: appH L1-30 (Problem A ledger label), L140-169 (the A_{4,12} definition at L146 and Weyl pairs), L1125-1204 (KMS obstruction L1141-1142, half-sided standard pair), L1250-1322 (Euler elements, L1259/L1264), L1323-1412 (quadratic fluctuations; the symmetry class L1354-1364; input (a) L1374), L1603-1799 (items 191-201 paragraphs, the Missing-step anchor L1788-1795). Also `ch17-agenda.tex` L368-457; `reports/graph/frontier.yaml` (fullness-edge record, `dispatch_order_post125`, `post125_decision`, the head-edge `park_note` unblock grounds, `no_gos_summary`); `reports/ledger.md` ## 197 and ## 201; `reports/sme-scout-20261212-1803.md` (full); `scratch/digest.md` (navigation); `bib/namcg.bib` (Chatzistavrakidis2011 L823, MorinelliNeeb2023Euler L1409). No unreadable files.

## Claim under review

**Claim (payload, word by word):** (a) A_{4,12} has derived algebra span(E_2,E_3), a two-dimensional proper ideal, so it is not simple, and the simple-Lie-algebra hypothesis of the Morinelli--Neeb--Ólafsson orthogonal-Euler-pair classification does not apply; (b) its centre is trivial and Der = ad, so every derivation is inner and the identity component of Aut consists of inner automorphisms; (c) **within the class of transformations that preserve the kinetic action, preserve the bracket relations up to an overall sign, and fix the background, the recorded symmetry class X_k ↦ R_k^l U X_l U^* + c_k "is full: the continuous part of any such transformation is exactly the flow Ad h_P^{it}"**, making the uniqueness conclusion "absolute within the bracket-preserving class rather than merely class-relative"; (d) symmetries outside the class are not excluded; (e) classification sentence: "These are an exact Lie-algebra computation, an exact derivation-algebra classification **and a bounded fullness theorem** within an exactly scoped class."

**Original target (frontier edge `A.map.rank4-symmetry-class-fullness`, chain-4 dispatch HEAD):** a derivation that the symmetry class of appH L1354-1358 is the FULL symmetry group of the action, or an explicit larger class, so that the uniqueness conclusion (appH L1359; item-193 C7, appH L1654) is not class-relative. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (appH L16-17, quoted verbatim; ch17 L378 consistent).

## Checks performed

**Directly verified (re-run this round):**
- **All pins re-hashed independently:** PRE `1ef012cd…`/1,210,202 B/6,127 CRLF/no BOM ✓; `payload_src_r1.tex` `2ec47c6a…`/1,740 B ✓; INS (CRLF) `4325bac4…`/1,770 B/28 CRLF ✓; POST `78f0267f…`/1,211,972 B/6,155 CRLF ✓; `proposal-r1.md` `ec744d19…`/16,050 B ✓. Insert-only proved by my own slicing: POST minus the INS slice == PRE byte-exact; delta = 1,770 = len(INS) ✓.
- **`verify202_r1.py`:** re-run, 23/23 PASS, ALL CHECKS PASSED ✓.
- **`make202_r1.py`:** re-run; all guards and controls fired (kit selftest 23 controls, escape-survival, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence, closer/fullness-presence, status-token, label, POST accounting, insert-only slicing); outputs regenerated **byte-identical** (appH-spliced-r1.tex `78f0267f…` and splice-r1.txt `ebef5580…` unchanged before/after) ✓.
- **`test_pins_r1.py`:** ALL PINS VERIFIED ✓. **`payload_kit.py selftest`:** SELFTEST PASS (23 controls) ✓.
- **`cert202_r1.py`:** re-run; the compile certificate genuinely **PASSED on the merits** — CERT PASS, 537 pages, 0 overfull hbox (total 0, >2pt 0, max 0.000pt), closer probe 22, all 7 content probes = 1, undefined/multiply-defined references 0, `git diff --check` clean with the trailing-space control fired. **But the script's own verdict branch is broken** (F-3): it tests `'CERT PASS' in result` where `result` is the `(ok, lines)` tuple returned by `pk.compile_cert` (payload_kit.py L424 `return ok, out`), which is always False, so it always takes the failure branch and crashes with `UnicodeEncodeError` on the ✗ character under cp1252. The evidence of the pass is genuine (printed result tuple); the script misreports.
- **Independent re-derivation (my own script, exact sympy/rational arithmetic, run outside the repo, with my own teeth):** structure constants from the manuscript definition (appH L146) rebuilt independently; antisymmetry ✓; Jacobi via [ad_i,ad_j]=ad_{[ei,ej]} ✓; [g,g] = span(E_2,E_3), rank 2, zero E_0/E_1 components, full (E_2,E_3) projection ✓; span(E_2,E_3) ideal and proper ⇒ **not simple** ✓; centre trivial ✓; **dim Der = 4** via exact nullspace of the 64-equation derivation system ✓; the four inner derivations ad_{E_k} independent (rank 4) and Im(ad) ⊆ Der with dim Im(ad) = dim g − dim Z = 4 ⇒ **Der = Im(ad), all inner** ✓; ad_{E_0} eigenvalues {0,0,1,1} ✓; ad_{E_1} eigenvalues {0,0,±i} ✓; **e^{π ad_{E_1}} = e^{iπ ad_{E_0}} = diag(1,1,−1,−1) exactly** ✓; ad_y characteristic polynomial = λ²((λ−g_0)²+g_1²), i.e. eigenvalues {0,0,g_0±ig_1}, matching appH L1259 exactly ✓. **Teeth all fire:** T1 [E_0,E_2]=2E_2 breaks Jacobi ✓; T2 abelian algebra gives dim Der = 16 (solver detects outer derivations) ✓; T3 su(2) derived rank 3 (the proper-ideal test fires in the other direction) ✓; T4 span(E_0,E_2) detected as non-ideal ✓; T5 wrong involution diag(1,1,1,−1) detected ✓. (Note: my first two runs had scratch-script orientation bugs — a sympy `Matrix(list_of_columns)` flattening artifact and a wrong su(2) embedding — both fixed and re-verified; the mathematics was never in doubt.)
- **Literature:** fetched the arXiv:2508.10960 (MNO I) abstract — it states "We also classify orthogonal Euler pairs **in simple Lie algebras**" and the fundamental-group results cover "arbitrary finite-dimensional Lie algebras". The proposal's Feed-2 bound (classification does not apply to the non-simple A_{4,12}; fundamental-group results not excluded) is **correct against the record**. The scout's hypothesis-class caution was accurate. Bib entries Chatzistavrakidis2011 and MorinelliNeeb2023Euler are pre-existing; the payload adds no citations (zero `\cite`), so no citecheck was due; I did not add or need any bib entry.
- **Hygiene on bytes:** payload pure ASCII, pure LF source / pure CRLF insertion, no BOM; zero `\ref`, `\cite`, `\label`, `\eqref`; zero status tokens, no closure language, no process language; math spans never cross a hard wrap (every line has balanced `$`), wraps at word boundaries — the 28-line structure is rendering-neutral; closer "and close nothing in Problem~A." 21 (PRE) → 22 (POST) ✓; file-level tokens unchanged: Status 11→11, CRITICAL PATH 12→12, PROGRAMME CONDITIONAL 61→61, `\label` 16→16, `\cite` 242→242 ✓. Payload placement confirmed in POST: content L1788-1814, blank L1815, anchor L1816.
- **Baseline page count:** the cert compiled the spliced file at 537 pages; the baseline 537 is the recorded item-201 figure (ledger ## 201). I did not recompile the baseline this round; delta 0 rests on the cert's 537 matching the recorded baseline, and the insert-only +1,770 B (~28 reflowed lines) is consistent with no page shift. Stated honestly as corroborated, not independently recompiled.

**Not verified / out of scope:** the MNO I full text (abstract only, as the scout also records); the Koot LMP and other scout feeds (not consumed by this package); the item-201 baseline recompile (see above).

## Findings

**F-1 (BLOCKING). Location:** `payload_src_r1.tex` lines 11-18 and 21-23 (POST L1798-1805, L1808-1810). **Finding:** the payload asserts the bounded fullness theorem as an established result — "the recorded symmetry class … **is full**: the continuous part of any such transformation is exactly the flow" and "These are … **a bounded fullness theorem** within an exactly scoped class" — but the proposal explicitly states the proof is **not completed**: claim classification item 4 says "CONDITIONAL … the proof structure is outlined but the full proof requires the background-fixing and action-preservation analysis" (proposal L122), and Remaining open step 3 says "Prove the full proof of the bounded fullness theorem: … the full proof requires completing the background-fixing and action-preservation analysis" (proposal L209). **Reason:** rule 6 requires the claim classification in the text to match the proof status. The fullness direction — that *every* transformation satisfying (i)+(ii)+(iii) lies in (essentially) the recorded class — requires proof-structure steps 3 (background-fixing) and 4 (action-preservation), which the proposal declares undone; the manuscript's L1354-1359 proves only the class-relative statement (symmetries *of the class* = the flow), never the upgrade. The outlined structure is also internally inconsistent with its conclusion: step 3 ("Φ(iℓE_k) = iℓE_k", pointwise background-fixing) forces the automorphism to be the identity and *excludes* the flow, which shifts X_0 by 2ℓt, while the conclusion includes the flow; and hypothesis (iii) "fix the background" is precisely the unresolved rank-5 reading that the proposal lists as open (L207) and the payload disclaims resolving (payload L26). **Required action:** reword the payload so the fullness theorem is recorded as an outlined program / conditional structure matching the proposal's own classification (corrected snippet below); the fullness derivation itself remains open and is blocked on the rank-5 reading edge — completing it is new research, not a correction.

**F-2 (MAJOR). Location:** `payload_src_r1.tex` lines 11-16 (POST L1798-1803). **Finding:** the theorem statement omits the recorded scoping. appH L1359 states the uniqueness "**for the time index on E_2 or E_3**" and adds "when all w_k are equal the rotations generated by E_1, with the rotation of the labels 2, 3, are added". The payload's unqualified "the continuous part … is exactly the flow" is over-scoped: in the all-w_k-equal case the record admits additional continuous symmetries, so the statement as written is false there. **Required action:** carry the time-index qualification (and the all-equal exception) in any fullness statement — folded into the corrected snippet.

**F-3 (MINOR, pack hygiene). Location:** `cert202_r1.py` lines 69-76. **Finding:** `if 'CERT PASS' in result` tests membership in the `(ok, lines)` tuple, always False, so the script always reports failure and crashes on the ✗ character under cp1252; the certificate itself passed. **Required action (recommended, no manuscript impact):** test `result[0]` or join `result[1]` before the substring check.

**F-4 (MINOR). Location:** `proposal-r1.md` "Alternatives rejected" (L178-182). **Finding:** the feed-weighing record covers Feed 1 (ANS/Schober, rejected as too heavy) but omits Feed 3 (Koot spectral nesting), which the fresh scout ranked third with feasibility "moderate-to-low" and noted "partially serves the deprioritized rank-6 edge". **Required action:** record the omission or the reason (the proposal folder is not integrated text).

**F-5 (MINOR, optional). Location:** `payload_src_r1.tex` lines 5-6. **Finding:** the payload names the Morinelli--Neeb--Ólafsson orthogonal-Euler-pair classification without a citation. The classification is arXiv:2508.10960 (published Forum Math 2025, DOI 10.1515/forum-2025-0365 per the scout's Crossref verification; the arXiv page itself shows no journal ref). **Required action:** if the sentence stays, consider adding the bib entry via the citecheck pipeline; the negative-applicability statement is verifiable from the abstract as it stands, so this is optional.

**F-6 (MINOR, record only). Location:** `verify202_r1.py` section 7. **Finding:** the pack's "teeth" are direct-comparison checks (an injected wrong value compared against the correct one) rather than pipeline teeth (re-running the check logic on wrong data); they confirm detection but not that the main checks reject wrong inputs. My independent script supplies pipeline teeth (T1-T5 fire on the actual check logic), so the mathematics is covered. **Required action:** none on the pack; recorded for the record.

**Wording observation (not a finding):** "the multiplicity-unitary maps noted above" — the maps are noted in the manuscript at L1374 (above the insertion point), not within the payload itself; acceptable as a document-internal reference, and the payload correctly keeps them *outside* the bracket-preserving class, consistent with item-197/198's multiplication-member side (a disjoint object: family unitaries on the multiplicity factor K versus transformations of the matrix configuration).

## Scope of what is established

**PROVED (established; exact; gatekeeper-independently re-derived):** the A_{4,12} structure constants, antisymmetry and Jacobi identity; derived algebra = span(E_2,E_3), rank 2, a proper nonzero ideal ⇒ **A_{4,12} is not simple**; trivial centre; dim Der = 4 with independent inner derivations ⇒ **Der = ad, all derivations inner**; Aut^0 = inner (standard Lie theory given Der = ad); ad_{E_0} eigenvalues {0,0,1,1}; ad_{E_1} eigenvalues {0,0,±i}; e^{π ad_{E_1}} = e^{iπ ad_{E_0}} = diag(1,1,−1,−1); ad_y eigenvalues {0,0,g_0±ig_1}. These **verify** the recorded claims at appH L1355 (innerness), L1264 (involution) and L1259 (eigenvalues). **DERIVED.**

**BOUNDED NEGATIVE (established, hypothesis-class):** the MNO I orthogonal-Euler-pair classification (simple Lie algebras) does not apply to A_{4,12} (not simple); this bounds the scout's Feed 2 within its exact hypotheses. The fundamental-group results (arbitrary finite-dimensional Lie algebras) are not excluded by this bound. **DERIVED** as a hypothesis-class bound; it rules out importing the MNO I classification, not the MNO programme.

**CONDITIONAL / OUTLINED (NOT proved):** the bounded fullness theorem within the bracket-preserving, background-fixing class. The proof structure is outlined (automorphism classification + background-fixing + action-preservation); steps 3-4 are not completed; hypothesis (iii) uses the unresolved rank-5 reading; the statement omits the recorded time-index qualification. **PROGRAMME-CONDITIONAL. OPEN.**

**OPEN:** the fullness edge's original target (a derivation that the symmetry class is the full symmetry group, or an explicit larger class); symmetries outside the bracket-preserving class, including the Y(1⊗V)Y* maps at appH L1374; the rank-5 "fixes-background-reading". Problem A remains **OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL** (labels untouched; the payload carries zero status tokens). **Still OPEN.**

**Avenues that could still favour the derivation (ranked, per the autonomous-mode directive):** (1) resolve the rank-5 "fixes-background-reading" edge — the bounded fullness theorem's hypothesis (iii) is blocked on it, so this is the upstream gating step for completing the outlined program; (2) complete proof-structure steps 3-4 within the recorded class (the background-fixing and action-preservation analysis the proposal names); (3) characterise symmetries outside the bracket-preserving class (the Y(1⊗V)Y* question at L1374) — the genuine residual the scout identifies; (4) the ANS/Schober normal-form reduction (Feed 1) as a classification-layer instrument for a reformulated fullness question, per the scout's calibration. None of these is originated here; each is correctly scoped by the proposal's own remaining-open-step section.

## Framing audit

The fullness edge is the positive-aimed untried dispatch head (`dispatch_order_post125` entry 1), so this **is** a dispatch on it — not the rule-2a deprioritized pattern. What lands: (a) the mandatory hypothesis-class check resolved honestly (MNO I does not apply to A_{4,12}) — a genuine, bounded constraint on one literature route; (b) explicit verification of the recorded innerness/involution/eigenvalue claims — consolidation, not new physics; (c) an outlined fullness program — not a derivation. What does **not** land: the edge's target. The package's headline positive claim is unproven and must be downgraded (F-1). The redirect that follows from the sources — the fullness derivation remains open, blocked on the rank-5 reading edge — is exactly what the proposal's own remaining-open-step section and the frontier's unchanged `missing_inputs` record. Significance: modest but real and honest for the dispatched head; not a breakthrough, not a milestone. The package is coherent (all claims share the A_{4,12} Lie-theoretic context and the fullness question); not fragmented, not bundled-unrelated.

## Unblock-ground facts for the post-126 pathfinder (decision left to the frontier)

The head edge's `park_note` unblock ground (iii) reads: "the fullness edge landing positively and re-framing the selection premise (**a proof that the stated symmetry class IS the full symmetry group** would upgrade the uniqueness conclusion the selection consumes)." Recorded facts:

1. Item 202 dispatched the fullness edge. Its result is: established Lie-theoretic verification + a hypothesis-class bound (MNO I inapplicable) + an **outlined, unproven** bounded fullness program.
2. The package does **not** provide "a proof that the stated symmetry class IS the full symmetry group" — its own closer says so ("They do not prove that the stated symmetry class is the full symmetry group of the action without the bracket-preserving restriction") — nor does it provide a *proven* bounded fullness theorem (F-1: the proposal itself classifies it CONDITIONAL with steps 3-4 undone).
3. The edge's `missing_inputs` ("no source derives the fullness of the symmetry class, nor names a larger class") are **unchanged** by this package.
4. The new established content (non-simplicity ⇒ MNO I inapplicable; innerness verified) constrains one literature route and confirms one recorded input; it does **not** re-frame the selection premise.
5. Completing the fullness derivation is blocked on the rank-5 "fixes-background-reading" edge (hypothesis (iii) reading), per the proposal's own remaining-open-step 2.
6. Whether the parked head edge unblocks on these facts is the pathfinder's decision; the facts above are the record, and I decide nothing.

## Prior-claim / consistency adjudication

**No PRIOR-CLAIM-ERROR.** The package *verifies* appH L1355 ("since all derivations are inner"), L1264 (the involution identity) and L1259 (the eigenvalue claim) — all correct as recorded. The payload's "absolute within the bracket-preserving class rather than merely class-relative" would *overstate* the recorded L1359 uniqueness if integrated as-is (part of F-1), but it does not contradict any merged claim. Items 197/198/201 records are consistent: the bracket-preserving class (transformations of the matrix configuration) and the multiplication members (family unitaries on K) are disjoint objects, and the payload's residual note keeps them apart correctly — no overlap-contradiction with item-197's lifted-family fullness within multiplication members (appH L1718-1729) or item-198's all-orders invariance (L1731-1756). The KMS obstruction (L1141-1142), `ass:dictionary`, the Missing step (L1788-1795) and items 191/192 are untouched; spacetime stays emergent; no GMA instantiation; arXiv:2502.01581v1 is not cited. Insert-only adjudication: the payload makes no integrated passage false or stale; **no secondary replacement is needed** — the fix is within the payload itself.

## Milestone / flag reasoning

M1: no critical-path step derived (the fullness target is not achieved; the verified content confirms a recorded input). M2: the MNO bound is a hypothesis-class clarification of a scout feed, not a no-go against a route the manuscript keeps open — the consumed Morinelli--Neeb 2022 theorem (Thm 3.1/3.7 at L1281/L1299/L1380) is untouched and its application unaffected. M3: no prior claim wrong. M4: no status/priority/completion change. M5: no structural/core change. **MILESTONE: none** — the researcher's "Routine" assessment is correct. FLAGS: none — no label change, no author decision, no breakthrough, no prior-claim error, no SME consult needed (I settled the MNO hypothesis question myself from the arXiv record), and the minor wording/record items (F-3 to F-6) ride along with the required revisions.

## Scan coverage

Digest + targeted reads (ranges listed under Source reading). Protocol 3(a) full scan **not due at ordinal 126** (discharged at 123; next due 128) — targeted reads suffice and no full scan is claimed. Protocol 3(c) does not fire (payload bytes change no definition/assumption/scope/status). `dirty-chapters: yes` is expected and handled by reading the affected passages directly per CLAUDE.md 3(d).

## Recommended disposition

**REVISE — do not integrate as-is.** Apply the corrected snippet below (resolves F-1 and F-2), re-pin the payload source, re-run the full pack (`verify202`, `make202`, `test_pins`, `cert202`), and fix the cert script's verdict branch (F-3, recommended). Record the Feed-3 omission (F-4) and optionally add the MNO citation (F-5). The fullness derivation itself remains open (blocked on the rank-5 reading edge) and is not a correction but new research; if the researcher instead wishes to *assert* the fullness theorem, steps 3-4 must first be completed, which is a new derivation, not a revision.

## Corrected snippet

No new physics or assumptions is introduced: the correction only records the fullness theorem as the outlined program the proposal itself describes (claim classification item 4; remaining open step 3), restores the recorded time-index scoping (appH L1359), and keeps every established Lie-theoretic claim. Replace `payload_src_r1.tex` (LF source) with:

```latex
\paragraph{Lie-theoretic structure of $\mathcal A_{4,12}$ and bracket-preserving fullness.}
The realised algebra $\mathcal A_{4,12}$ has derived algebra
$[\mathcal A_{4,12},\mathcal A_{4,12}]=\operatorname{span}(E_2,E_3)$,
a two-dimensional proper ideal, so $\mathcal A_{4,12}$ is not simple;
the simple-Lie-algebra hypothesis of the Morinelli--Neeb--\'{O}l\'{a}fsson
orthogonal-Euler-pair classification therefore does not apply to it.
Its centre is trivial and
$\operatorname{Der}(\mathcal A_{4,12})=\operatorname{ad}(\mathcal A_{4,12})$,
so every derivation is inner, as used above, and the identity component of
the automorphism group consists of inner automorphisms.
For the transformations of the matrix configuration that preserve the
kinetic action, preserve the $\mathcal A_{4,12}$ bracket relations up to an
overall sign and fix the background, the fullness of the recorded symmetry
class $X_k\mapsto R_k{}^lUX_lU^*+c_k$ -- that the continuous part of any
such transformation is exactly the flow $\operatorname{Ad}h_{\mathrm P}^{\mathrm it}$
for the time index on $E_2$ or $E_3$ -- is an outlined program, not a
theorem proved here: such a transformation induces an automorphism of
$\mathcal A_{4,12}$ up to sign, the identity component consists of inner
automorphisms, and the background-fixing and action-preservation analysis
that would complete the argument is the open step.
The uniqueness conclusion for the time index remains class-relative, as
recorded above. Symmetries outside the bracket-preserving class,
including the multiplicity-unitary maps noted above, are not excluded by
this argument. These are an exact Lie-algebra computation and an exact
derivation-algebra classification, with the fullness argument left open.
They do not prove that the stated symmetry class is the full symmetry
group of the action, resolve the reading of a background fixed when the
flow shifts $X_0$, treat an interacting action, and close nothing in
Problem~A.
```

This snippet was checked for LaTeX hygiene (math spans within lines, wraps at word boundaries, no `\label`/`\cite`/`\ref`, no status tokens, pure ASCII, closes with the required "and close nothing in Problem~A." token). The integrator must re-derive the CRLF form and re-run the cert before integration; the pins in this review apply to the r1 bytes and will change once the payload is revised.