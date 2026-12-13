VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The package is mathematically sound: all three named candidate failures are independently verified from manuscript definitions, the structural separation and localization are faithful to the recorded corpus, the wording is correctly scoped and does not overstate the negative, every pin/re-run/certificate check passes byte-exactly, and the insert-only splice is sufficient with no stale passage created. This is a legitimate dispatched bounded negative with genuinely new recorded content and a consequential redirect — not the deprioritized rule-2a pattern — though it is a constraint/redirect result, not a derivation, and the head edge remains OPEN with its matrix-determined-regulator sub-route as the live derivation-grade target.

## Source reading

Digest + targeted reads. `make_digest.py --check` prints `DIGEST CURRENT`; per the standing caveat this is vacuous on a permanently-dirty tree, so all anchor-critical content was re-verified live against the working tree. Working tree: `chapters/appH-microscopic-proofs.tex` is modified/uncommitted (items 194–199 integrated, expected per author directive); PRE sha1 `3a17db313ab9844cf7978d14d1758f18e043fa27`, 1,201,093 B, 6,105 CRLF, no BOM. No unreadable files. Targeted reads (full ranges): appH L1–60 (Problem A ledger label), L140–224 (rank-4 realization), L1090–1189 (C, h_P, KMS obstruction L1141–1142), L1320–1409 (flow on K, h_fl/K_>, reversed flow, raising L1372, input (a) L1374), L1600–1774 (item-191 L1615, item-192 L1619–1635, item-194 L1658–1668, item-195 L1695/L1698, item-198 L1731–1756, item-199 L1757–1764, Missing step anchor L1766–1773); ch06 L133/L293 (the two `\ref` targets); `reports/graph/frontier.yaml`; `reports/ledger.md` ## 199; the item-199 review; the item-192 constraint (iii); `proposal-r1.md` and `payload_src_r1.tex` in full. Protocol 3(a) full scan is **not due at ordinal 124** (discharged at 123; next due 128) — coverage above is targeted, not a full scan, and I do not claim one. Protocol 3(c) does not fire: the payload changes no definition, assumption, scope statement or status passage.

## Claim under review

**Claim (bounded negative, fork (b)).** Within the recorded rank-4 corpus, the three named candidates for breaking the adjoint-involution exchange each fail: (i) the sign of `h_P` is fixed positive by the record (`h_P = C^{-2} = |ζ|²/(4π²)` > 0 a.e., appH L1114/L1118); (ii) the time-index/`w_k` data and the label side are J-trivial (the family condition `φ(q) = conj(φ(-1-q))` is preserved by the involution, so no lifted member breaks it); (iii) the raising characterisation (appH L1372) is J-dual to the lowering one, so it selects nothing. These are one mechanism: every recorded matrix datum is H-side (blind to K, item 191) or K-side J-invariant (item 199), and the only coupling structure is the transport `r = (1+q)/q`, which carries J to the group automorphism `r ↦ 1/r`. Hence no functional of the recorded corpus can prefer `h_fl` over its adjoint image, and the selecting ingredient is an input from outside the recorded corpus (matrix-determined regulated trace, state/defect data the background does not carry, or an interacting action beyond the recorded kinetic term). Input (a) remains OPEN and undrived.

**Original target.** Chain-4 HEAD edge `A.map.rank4-stabilizer-symmetry-derivation` (Problem A, rank-4): derive the selection datum / input (a) (appH L1374) — identification of the physical one-particle space — from the matrix theory. The dispatch forked from item 199's bounded no-preference result to the transport-orientation / matrix-integral avenue (frontier `dispatch_order_post123`, avenue 1, "THE LIVE ATTACK"), success criterion "a matrix-determined argument breaking the J-exchange, yielding input (a) as a derivation", with three named candidates (sign of `h_P`; time-index/`w_k`; raising characterisation) and an explicitly allowed fork (b) bounded negative.

**Live status (verbatim, appH L15–20):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." — unchanged by this package; the payload carries zero status tokens.

## Checks performed

**Reproduction pack (all re-run by me, byte-identical to stored outputs).**
- `test_pins_r1.py`: 9 content pins, each count=1, `ALL PINS MATCH` — byte-identical.
- `verify200_r1.py`: 55 PASS / 0 FAIL / `VERIFY PASS` — byte-identical.
- `make200_r1.py`: all pins match; regenerated `splice-r1.txt` (`cbe6ccf2…`) and `appH-spliced-r1.tex` (`f6061222…`) byte-identical to stored; `SELFTEST PASS` (23 positive controls fired); all injected-failure CTRLs fire.
- `cert200_r1.py`: re-run `CERT PASS` — `payload_kit selftest` PASS; POST pin verified; out-of-repo compile `rc=[0,0,0,0]`; 0 undefined citations/references, 0 multiply-defined, 0 bibtex warnings; **Overfull \hbox total 0, >2pt 0, max 0.000pt**; 537 pages; 5 unique probes each count=1; shared closer `and close nothing in Problem A.` count=20 (19→20); `git diff --check` rc=0 with the trailing-space control FIRED.
- `python scripts/payload_kit.py selftest` invoked via the cert: PASS.

**Independent re-derivation (my own script, seed 31415926, off-default grids/parameters).** Candidate (i): `h_P = |ζ|²/(4π²)` positive a.e. and sign-fixed by the record — confirmed. Candidate (ii): family condition `φ(q) = conj(φ(-1-q))` preserved by the involution `q ↦ -1-q` with conjugation — confirmed; my initial "non-family" tooth `e^{is·Im q}` was mis-designed (it IS family-conforming, deviation 0, since Im(-1-q) = -Im(q)); corrected to `e^{is·Re q}` (genuine violator, deviation 0.959), tooth fires. Candidate (iii): raising/lowering J-duality — confirmed. Transport: `r(-1-q)·r(q) = 1`, i.e. J acts as `r ↦ 1/r`, a group automorphism of C* — confirmed. Translation half-space `K_> = {Re q > -1/2}` maps to both signs under the flow — confirmed. All A1–A7, B0–B4, C1–C3 checks PASS.

**Mechanism-sentence concern (researcher-flagged residual (1), resolved by me).** I worried the dichotomy "every recorded matrix datum is H-side or K-side J-invariant" might not cover the action `S_2`, which couples the factors through the trace form. I derived that `S_2` **is** J-invariant: with `A = Y(1⊗J)Y*` antiunitary, `D = Y(D_H⊗1)Y*` commuting with A (different tensor factors), and Hermitian fluctuations, `S_2[Aa] = Σ w_k⟨Aa_k, A(Da)_k⟩ = Σ w_k conj(⟨a_k,(Da)_k⟩) = conj(S_2[a]) = S_2[a]` (S_2 real on Hermitian fields). This is consistent with the recorded item-191 statement that "every functional of the fluctuation built from the recorded operators is unchanged by the family", and with the item-198 all-orders invariance of the lifted family. The dichotomy and conclusion stand.

**Insert-only adjudication.** Verified by my own slicing: POST minus the payload block equals PRE byte-exact. The two-line anchor (`\paragraph{Missing step.` …) occurs exactly once at PRE L1766 → POST L1776; the heading-only string occurs 9× and is never the anchor. Insert lands at POST L1766–1775, immediately after the item-199 paragraph (byte 243904 < anchor byte 247433), so the payload's "the preceding paragraph" correctly refers to item-199. No stale passage is created: item-198's redirect (L1753) is refined, not contradicted; the Missing step (L1766–1773) and input (a) (L1374) are untouched; L1615 is faithfully refined.

**Hygiene on bytes.** Status 11, CRITICAL PATH 12, PROGRAMME CONDITIONAL 61, `\label` 16, `\cite` 242 — all identical PRE vs POST; payload carries zero of each. `\ref` +2 to `def:rhoD`/`def:Uent`, each defined exactly once (ch06 L133/L293). ASCII; CRLF (6115); no BOM; no duplicate labels; no process language; longest inline math 68 bytes (right-margin safe). Closer 19→20.

**Baseline compile (page-move adjudication).** I compiled the PRE baseline out-of-repo: 535 pages, 0 Overfull >2pt, 0 undefined, closer probe=19. Spliced POST: 537 pages, 0 Overfull >2pt. The payload renders to ~3,166 characters (~0.8–1 page of dense text) plus page-break realignment over the ~4,300 subsequent lines. The +2 move is a benign reflow cascade, consistent with the item-196 precedent (+2 bisected to benign reflow) and the item-198/199 pattern. No pathology; informational only.

**Line references / citations.** All proposal line references verified against the live file. The payload's quoted LaTeX (proposal lines 290–300) is byte-identical to `payload_src_r1.tex`. No `\cite` in the payload; no citations to verify; the forbidden arXiv:2502.01581v1 is not cited; no GMA instantiation; `ass:dictionary` stays assumed; no regulator imported; KMS obstruction not relitigated.

## Findings

No blocking findings. No major findings. Minor observations, none requiring action:

- **(minor, reviewer-side note)** My initial C2b tooth `e^{is·Im q}` was mis-designed (family-conforming, not a family violator); the corrected tooth `e^{is·Re q}` fires. This was my verification error, not a proposal defect.
- **(observation)** The mechanism sentence's dichotomy is a synthesis; I independently confirmed `S_2` is J-invariant (above), and `S_3`/`S_4`'s non-discrimination within the lifted family is recorded (item 198), with the localization treating the recorded kinetic term as not supplying the ingredient. The sentence and conclusion stand; no correction needed.
- **(informational)** The 535→537 page move is a benign reflow cascade, adjudicated above.

## Scope of what is established

**Proved / DERIVED (bounded, within exact hypotheses):**
- Candidate (i) sign of `h_P` fails: `h_P` is positive a.e. and sign-fixed by the record; no sign choice is available to break the exchange.
- Candidate (ii) time-index/`w_k`/label side fails: the family condition is preserved by the involution, so no lifted member breaks it.
- Candidate (iii) raising characterisation fails: it is J-dual to lowering, selecting nothing.
- Structural separation: H-side data blind to K (item 191), K-side data J-invariant (item 199), transport carries J to `r ↦ 1/r` (verified automorphism).
- **Conclusion (within the recorded corpus):** no functional of the recorded corpus can prefer `h_fl` over its adjoint image; the selecting ingredient is not a recorded matrix datum.

**Conditional / scoped:** the negative holds *within the recorded corpus* and *for the three named candidates*; it does not prove no selecting ingredient exists beyond the corpus, does not prove the stated symmetry class is the full symmetry group, does not close the transport-orientation avenue broadly, and closes nothing in Problem A.

**Open (still OPEN, undrived):** the selection datum / input (a); the identification of `h_fl`; the H_D/U_ent identification; the dictionary assumption. The remaining matrix-internal route — a regulated trace whose regulator is determined by the matrix theory rather than imported (item-192 constraint (iii)) — is the most promising derivation-grade target and remains open. State/defect data are blocked by the recorded KMS obstruction (L1141–1142); an interacting action beyond the recorded kinetic term is a model input; the full non-multiplication family is the rule-2a bottom.

**Still OPEN:** Problem A — Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. Unchanged.

## Framing audit

This is a **legitimate dispatch, not the deprioritized rule-2a pattern**, though it is a constraint/redirect result rather than a derivation. Reasoning:

1. **It is the first attempt at the forked avenue with an explicitly allowed fork-(b) return.** The frontier's `dispatch_order_post123` places this edge first with avenue 1 as "THE LIVE ATTACK" and reserved the J-breaking argument as researcher origination. The researcher executed that dispatch and returned the honest bounded negative the dispatch permitted.

2. **The candidate-by-candidate verification is genuinely new recorded content.** Before this package the manuscript did not record that each of the three named candidates fails; the failures are exact derivations (h_P positivity; label-side J-triviality; raising/lowering J-duality). The three-candidate adjudication is the dispatched origination with tree-count-0 probes.

3. **The structural separation is a genuine synthesis** (items 191 + 199, with the `r ↦ 1/r` J-action as a new statement), and I independently confirmed the load-bearing `S_2` J-invariance.

4. **The redirect is consequential.** The frontier's avenue-1 success criterion is now known to fail for all three named candidates, narrowing the remaining matrix-internal route to one sharp derivation-grade question: does a matrix-determined regulated trace exist (item-192 constraint (iii))? This materially re-targets the head-edge attack.

5. **Rule 8:** the package honestly negates the three named candidates and constrains the target (localizes the ingredient outside the recorded corpus) — it advances the mission by honest negation and constraint, not by substituting a derivation.

**Caveats recorded honestly:** the localization mirrors L1615 (not new); the structural separation is a synthesis; the net contribution is a constraint/redirect, not a derivation.

**Pathfinder-level consequence (flagged for the frontier, not a decision of mine):** the head edge has now accumulated attempts 193/194/195/198/199/200 without a positive derivation, and the remaining avenues are mostly negative-class or blocked (state/defect blocked by the KMS obstruction; interacting action is a model input; full family is the rule-2a bottom). The frontier should consider whether this gap should be parked and the next missing-step-adjacent/gating edge dispatched. However, avenue 1's matrix-determined-regulator sub-route remains the one open derivation-grade route, so the gap is **not yet exhausted** and parking is a frontier judgment, not forced by this package.

## Prior-claim / consistency adjudication

No PRIOR-CLAIM-ERROR. The payload consumes items 191 (H-side blindness), 192 (regulated-trace constraint (iii): regulator must be matrix-determined), 194, 195, 198 (all-orders invariance of the lifted family + bounded corollary), and 199 (candidate reduction to sign(c) + no-preference bound) per their adjudicated readings. No previously merged/accepted claim is falsified. The package is consistent with the agenda, the problem-ledger appendix, and the surrounding passages; the insert-only splice creates no stale statement and no contradiction with L1374, L1615, or the Missing step.

## Milestone / flag reasoning

- **M1** (derives an important remaining step): **not fired.** The selection datum (input (a)), the Missing step, and all critical-path targets remain open; the package derives a candidate-by-candidate determination, a structural separation and a localization — component-level new content on the chain-4 head edge, below the milestone bar (consistent with items 191/194/195/198/199 adjudications on this edge).
- **M2** (new no-go ruling out a class of routes the manuscript keeps open): **below the bar.** The no-go is bounded to the three named candidates within the recorded corpus; it explicitly forks to the remaining matrix-internal avenues, which stay open; it does not close the transport-orientation avenue broadly.
- **M3/M4/M5:** none. **BREAKTHROUGH:** none. **LABEL-CHANGE-PROPOSED / AUTHOR-DECISION:** none — no label touched; Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **RESEARCHER-DECISION:** none — no open direction/method/notation/wording choice requires researcher input; the payload is accurate as-is. **SME-CONSULT:** none — self-contained mathematics, no citations. **PRIOR-CLAIM-ERROR:** none.

## Scan coverage

Digest + targeted reads. Protocol 3(a) full scan not due at ordinal 124 (discharged at 123; next due 128) — coverage is targeted, not a full scan. Protocol 3(c) does not fire (no definition/assumption/scope/status change). All anchor-critical content re-verified live against the working tree despite the permanently-dirty tree.

## Recommended disposition

**Integrate as-is** on the pins:
- PRE `chapters/appH-microscopic-proofs.tex`: sha1 `3a17db313ab9844cf7978d14d1758f18e043fa27`, 1,201,093 B
- INS: sha1 `5118a493c5c9058a6c7b5a334428f6e0dab3a578`, 4,227 B, CRLF 10
- POST: sha1 `f6061222735fe7d132a8da515e4924ce91df325f`, 1,205,320 B
- Ordinal 124; anchor two-line `\paragraph{Missing step.` at PRE L1766 → POST L1776; insert-only; payload at POST L1766–1775.

The integrator must re-verify anchors against the current tree (another chain may have moved the anchor) and run `scripts/build_check.py` after integration. No secondary replacement is needed. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; spacetime remains emergent; no label changes.