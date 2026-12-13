SCAN PASS A | files 29/29 FULL | contradictions: none | prior-claim candidates: none

Scan pass A for item 209 found nothing in the 29 files outside appH that contradicts the payload, no duplicate or conflicting labels, and no materially false earlier claim. I recorded a few minor wording and convention issues that already exist (below); none of them touches the payload. This pass gives no verdict; appH is covered by passes B1/B2.

**Setup**
- Payload pin: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/209-a-rank4-affinity-injective/payload_src_r1.tex` has sha1 `f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f`, which matches the dispatch pin. I read all 62 lines.
- The payload refers to one label, `def:rhoD`. Everything else it names (the background, D_0, U_0, ΔS, S_2/S_3/S_4, R_v, Z, the Weyl-pair irreducibility, A_{4,12}) is defined inside appH.
- HEAD is f7fe8a9. I read the working-tree files, not HEAD.
- Journal: `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk209-scan/passA-journal.md`, updated after each of 12 batches. That journal file is the only thing I wrote.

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

Line counts include each file's unterminated last line, so most are one more than `wc -l`.

## Findings against the payload

- **The kinetic action (`eq:Smatrix`).** It is defined once, at ch03 L143–157: the quartic commutator term with coefficient −1/(4g²), a cubic term, and a matter term. The payload uses only the quartic term, with no cubic coupling and no matter. That matches ch03 `rem:ch3-trace-quadratic` (L477–478), which uses the same branch.
  - ch09 L184–197 says boundedness from below in Lorentzian signature is "not solved here". The payload makes no boundedness claim, so there is no conflict.
  - No file other than appH states a symmetry group of the matrix action or anything about the rank-4 point.
- **The dictionary assumption (`ass:dictionary`).** It is defined once, at ch03 L345–364, and called "a matching condition, not an established result". ch03 L366 and ch16 L121 call it "the most important unproved … bridge", and ch16 L131–133 makes it the target of critical-path Problem A. The payload explicitly says it does not derive the dictionary assumption, which agrees with all of these.
- **The diamond state and modular Hamiltonian (`def:rhoD`).** Defined once, at ch06 L133–147 (H_D = −ln ρ_D). The payload's disclaimer that it does not "identify the generator of the flow with H_D of Definition def:rhoD" fits that definition.
- **A_{4,12}, U_0, D_0, Weyl pairs, rank-4.** A grep finds them only in appH. No other file makes a statement the payload could contradict.
- **Problem A in Chapter 17 (L377–378), verbatim:** "\emph{OPEN; CRITICAL PATH for the matrix-derived label.}"
  - L671–676: A and E sit outside the sequence and "may be attacked at any point". Also: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."
  - The completion criterion (L696–735) lists A, B, C, D1, E, F, G-derived and N. H, I and J are optional (L688, L747).
  - The payload adds no status, priority or completion text and ends "close nothing in Problem A". No contradiction. ch18 L46–47 and L65–66 and appB L114 also treat A as open and are consistent.
- **Labels.** No duplicate `\label` exists anywhere in `chapters/*.tex`. The payload's only reference, `def:rhoD`, resolves to a single definition.

## Minor issues already in the manuscript (none material, none affects the payload)

- **Unconditional bridge wording** (claims stated without their assumption):
  - ch05 L412–419: "Chapter 7 … obtains m_T→0", with no mention of Assumption `ass:EE`.
  - ch09 L179–182: "claims the first list", which includes boundedness of the matrix action. That reads awkwardly against L194–197, which says the Lorentzian bound is not solved.
  - ch09 L387: "The infrared metric theory is Einstein gravity…".
  - ch12 L399–400: "the derivation just completed".
  - appE L15–16: "NAMCG … is Einstein gravity plus an extra tensor".
  - Each of these is re-qualified nearby, which is why I don't treat them as prior-claim errors.
- **Hard-coded numbers instead of `\ref`:**
  - ch16 L215: "Theorems~7.3--12.4"; ch16 L276: "Theorem~7.3".
  - appE L227: "Theorem~7.3"; appE L292: "Assumption~E.1", which should be `\ref{ass:sqrt-mod}`.
  - ch17 L785–790: "Appendix~A…D". These letters are currently correct because the ledger appendix prints last.
- **Uncited literature:** appI L46–48 names "Banik et al. 2024; Pittordis, Sutherland & Shepherd 2025; quality-framework study 2026" with no `\cite` keys. Under rule 7 these are unsourced, but they lie outside the payload's scope.

END OF SCAN PASS A 209
