SCAN PASS A | files 29/29 FULL | contradictions: none | prior-claim candidates: none

Scan pass A for item 214 found nothing in the 29 files outside appH that contradicts the payload, no duplicate or conflicting labels, and no materially false earlier claim. One notation overload already in the manuscript is recorded below as minor (`g_YM` is used for two different couplings). This pass gives no verdict; appH is covered by passes B1/B2.

**Setup**
- **Payload pin:** `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/payload_src_r2.tex` has sha1 `f656799896cf04b7b865c73282c62ad466c5e3bd`, which matches the dispatch pin. I read all 35 lines.
- **What the payload refers to:** only `\eqref{eq:Smatrix}` and `\ref{def:rhoD}`. Everything else it names (D_0, U_0, ΔS, S_2/S_3/S_4, the class, δ_t, n, γ_V, T_c, κ, the scaling property, T_s, Q_j) is defined inside appH.
- **Tree:** HEAD is 8a505a4. I read the working-tree files. The only dirty file under `chapters/` is appH, which this pass does not cover.
- **Journal:** `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk214-passA-journal.md`, updated after each of 15 batches. That file, outside the repository, is the only thing I wrote.

## Coverage table (Read tool, every line)

| File | Lines read | Status |
|---|---|---|
| ch01-geometrogenesis | L1-400 | FULL |
| ch02-preliminaries | L1-584 | FULL |
| ch03-matrix-action | L1-919 | FULL |
| ch04-vierbein-emergence | L1-455 | FULL |
| ch05-lorentz-decomposition | L1-419 | FULL |
| ch06-entanglement-equilibrium | L1-462 | FULL |
| ch07-massless-tensor | L1-476 | FULL |
| ch08-heat-kernel | L1-413 | FULL |
| ch09-ultraviolet | L1-398 | FULL |
| ch10-lorentz-locking | L1-416 | FULL |
| ch11-conservation | L1-432 | FULL |
| ch12-hbev | L1-400 | FULL |
| ch13-cores-galaxies | L1-411 | FULL |
| ch14-dissipation | L1-412 | FULL |
| ch15-numerics | L1-331 | FULL |
| ch16-falsifiers | L1-363 | FULL |
| ch17-agenda | L1-794 | FULL |
| ch18-epilogue | L1-94 | FULL |
| appA-seeley-dewitt | L1-266 | FULL |
| appB-modular | L1-214 | FULL |
| appC-integrator | L1-219 | FULL |
| appD-empirical | L1-123 | FULL |
| appE-rar-bridge | L1-318 | FULL |
| appF-field-equation | L1-98 | FULL |
| appG-sector-entropy | L1-68 | FULL |
| appI-gaia-wide | L1-87 | FULL |
| appJ-summary | L1-126 | FULL |
| appK-endomorphism | L1-92 | FULL |
| appL-coupling | L1-62 | FULL |

Most counts are one more than `wc -l` because the last line of each file has no newline.

## Findings against the payload

- **`eq:Smatrix` and the coupling normalisation.** The action is defined once, at ch03 L142-157:
  - the quartic term has coefficient −1/(4g_YM²);
  - the cubic term, (1/3!) Tr(C[X,X]X), carries **no** g_YM factor;
  - the matter term is S_matter.

  The payload takes C=0 and no matter term. On that branch S_g = g⁻²S₁ holds exactly, and S_2, S_3 and S_4 each carry g_YM⁻², as the payload says. The payload's scope sentence excludes C≠0 and matter, and that exclusion is needed precisely because the cubic term is not proportional to g⁻². ch03 `rem:ch3-trace-quadratic` (L477-493) uses the same C=0 quadratic branch with −1/(4g_YM²), so the two agree.
- **Symmetries and coupling dependence elsewhere.**
  - No file other than appH states a symmetry group of the matrix action, a scaling or dilation property, or "uniform in the coupling". A grep for "uniform in the coupling", "scaling property" and "symmetry class" finds them only in appH.
  - ch09 L184-197 says Euclidean boundedness of `eq:Smatrix` follows from the sign of the quartic term and that the Lorentzian bound is "not solved here". The payload makes no boundedness claim.
  - `ass:local-lorentz` (ch10 L55-70) is a Presentation-B statement about `eq:Smicro`, not a symmetry claim about `eq:Smatrix`.
- **`ass:dictionary`.**
  - It is defined once, at ch03 L345-364, and called "a matching condition, not an established result".
  - ch03 L366 and ch16 L121 call it the most important unproved bridge. ch16 L131-133 makes it the target of critical-path Problem A, and ch16 L308-309 says Presentation A has not been reduced to B without it.
  - The payload says "derive the dictionary assumption" in its list of things it does not do. No conflict.
- **`def:rhoD`.** Defined once, at ch06 L132-147 (H_D = −ln ρ_D). The payload's disclaimer that it does not "identify the generator of the flow with H_D of Definition def:rhoD" fits that definition. ch18 L46-47 lists "the dictionary map into the modular Hamiltonian (Problem A)" as not obtained, which is consistent.
- **Problem A in Chapter 17.**
  - L377-378, verbatim: "\emph{OPEN; CRITICAL PATH for the matrix-derived label.}"
  - L671-676: A and E sit outside the sequence and "may be attacked at any point". Also: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."
  - The completion criterion (L696-735) lists A, B, C, D1, E, F, G-derived and N; H, I and J are optional (L688, L747).
  - The payload adds no status, priority or completion text and ends "close nothing in Problem A". ch18 L65-66 and appB L114 also treat A as open. No contradiction.
- **Labels.** No `\label` is duplicated anywhere in `chapters/*.tex`. `eq:Smatrix` (ch03:143), `ass:dictionary` (ch03:346) and `def:rhoD` (ch06:133) each have a single definition, and both payload references resolve. The payload defines no labels.

## Minor issues already in the manuscript (none material, none contradicts the payload)

- **`g_YM` names two couplings.** The ch03 table at L810 describes g_YM as "internal gauge coupling; enters the connection that eats Goldstones", and ch10 L226 writes "m_A∼g_YM v". Both use the Presentation-B meaning of the symbol that is also the coefficient of `eq:Smatrix`. The payload uses g_YM only as the `eq:Smatrix` coefficient, so nothing conflicts. If the payload is integrated, though, the record of how the action depends on the coupling will sit next to a second use of the same symbol. Possible later disambiguation; not required for item 214.
- **Unconditional wording, each re-qualified nearby** (unchanged since the item 209 pass):
  - ch05 L412-419: "obtains m_T→0".
  - ch09 L179-182: "claims the first list".
  - ch09 L387: "The infrared metric theory is Einstein gravity…".
  - ch12 L399-400: "derivation just completed".
  - appE L15-16: "NAMCG … is Einstein gravity plus an extra tensor".
- **Hard-coded numbers instead of `\ref`:**
  - ch16 L215 ("Theorems~7.3--12.4") and L276 ("Theorem~7.3").
  - appE L227 ("Theorem~7.3") and L292 ("Assumption~E.1", which should be `\ref{ass:sqrt-mod}`).
  - ch17 L785-790 ("Appendix~A…D").
- **Uncited literature:** appI L46-48 names Banik et al. 2024, Pittordis, Sutherland & Shepherd 2025, and a 2026 quality-framework study with no `\cite` keys.
- **Cosmetic:** ch06 L68 writes "Appendix~\ref{sec:status-A}--\ref{sec:status-B}", calling section labels "Appendix".

END OF SCAN PASS A 214
