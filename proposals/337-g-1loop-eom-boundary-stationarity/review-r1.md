I have completed all verification. Compiling my review.

---

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0

## Verdict

The bounded negative is mathematically sound, correctly scoped, cites the corpus accurately, and overclaims nothing — but the two load-bearing sentences of the proposed insertion each carry a wording defect (a dangling relative clause that conflates `ass:dictionary` with missing step (i), and a prepositional phrase whose natural reading reverses the central "(iii) is gated by (i)" dependency), and these must be corrected before the text enters the permanent record.

## Source reading

**digest + targeted reads + cross-chapter pattern scan.** `python scripts/make_digest.py --check` printed `DIGEST CURRENT`, but on this expected-dirty tree (standing rule) I treated that as no freshness evidence and re-verified every quote, anchor and line number directly against the working-tree bytes (branch `local/gpu`, HEAD `cd4bc37`; `chapters/appH-microscopic-proofs.tex` and `chapters/ch12-hbev.tex` modified by the just-integrated 336, plus `reports/graph/frontier.yaml`, `reports/ledger.md`). Per the author directive on expected-dirty, I applied protocol 3(d) by reading the affected passages directly: appH L9778–9856 (product-background factorisation, two-derivative `Γ_2`, `c_T`, closing "K not required to solve the EOMs" at L9799), L9905–9927 (χ potential, flat direction L9910), L9984–10150 (Problem G label, Status, bounded obstruction, Problem-A dependency L10040–10042, Missing step (i)–(iv) L10089–10100, 336 "Two readings"/"Tube geometry" L10102–10106, Relative-entropy L10108–10113); ch12 L135–224 (`ass:Sent-density`, `eq:Sent-exp`, `eq:BY`, `ass:bdy-EE`/`eq:bdy-EE`, `thm:Leff`); ch03 L138–172 (`eq:Smatrix`, cubic `C_{μνλ}` term L150–153); ch17 L495–512 and L740–752; frontier.yaml L11450–11504; ledger.md L10689–10768; bib L405–412; SME records sme-scout-20261114-0154.md L20 and sme-scout-20261015-1110.md L251. I also pattern-scanned (`one-loop`, `anharmonicity`, `boundary stationarity`, all insertion labels) across all 30 `chapters/*.tex` files — no contradicting or stale statement. **I do not claim a full line-by-line scan.** Trigger (a) (every 5th integrated item) may attach to 337 at integration (ledger counter shows 4 integrated: 321, 325, 326, 336); flagged for the orchestrator. No file unreadable.

## Claim under review

**Claim.** The G.1loop-eom route — boundary stationarity read as one-loop EOM stationarity on the product background `M×K` (Kumar–Steinacker 2312.01317 template) — **cannot derive `eq:bdy-EE`** within the corpus. The obstruction is a bulk/boundary type mismatch: the K-dependent two-derivative one-loop functional is a **bulk** (4d) functional whose variation is a 4d field equation on `M`, while `eq:bdy-EE` is a **3d boundary trace** built from the boundary stress `eq:BY` and the boundary entropy density `eq:Sent-exp`; the product-background computation supplies no boundary (`∂M` only via `ass:dictionary`, missing step (i), Problem-A-gated). Both recorded caveats confirmed (K not required to solve EOMs; `C_{μνλ}=0` removes the anharmonicity source). All five relaxations reduce to item (i)/Problem A or fail to produce a boundary condition.

**Original target (appH L10096–10097, verbatim):** "(iii) a derivation of the stationarity condition~\eqref{eq:bdy-EE} of Assumption~\ref{ass:bdy-EE}". Problem G ledger label (appH L9987–9991, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." — *Status: OPEN. Priority: CRITICAL PATH.* The package claims a bounded negative and structural data; it claims no derivation and changes no label.

## Checks performed

**Directly verified (my own checks):**
- **`Γ_2` bulk form** (appH L9787–9793): `-(1/32π²)∫(⅙W_R ρ R[g_ρ] + W_X ρ²X)`, `W_R=∫(ds/s²)(v^K-τ^K)`, `W_X=-⅛∫(ds/s²)τ^K` — matches the insertion's display; `c_T=⅙W_R-4W_X` (L9793); closing statement "a fuzzy space K that is not required to solve the equations of motion" (L9799) confirms caveat (a).
- **Caveat (b):** `C_{μνλ}=0` is a per-statement specialisation appearing at appH L178, L1357, L1878, L2190, L2336, L2379, L3413, L7455, L7666, L8237, L8259, L8308 and passim; the cubic term `(1/3!)Tr(C_{μνλ}[X^μ,X^ν]X^λ)` is ch03 L150–153. The anharmonicity source from a YM-type term is sme-scout-20261015-1110.md L251 ("S_YM=−∫√G ρ^{-2}FF … its variation defines an anharmonicity tensor C").
- **`eq:bdy-EE` is a 3d boundary trace** (ch12 L171–192): `eq:BY` π^ij with the `-(2/√|h|)δS_ent/δh_ij` term; `eq:Sent-exp` (ch12 L146–153) `S_ent=α₀Λ_UV³+…`, mass dimension three (`ass:Sent-density` L140–142).
- **Flat direction** (appH L9910): "At one loop alone δlnχ=½δlnλ is a flat direction" — confirms relaxation #2.
- **R3 lead** (sme-scout-20261114-0154.md L20) verbatim: "show its variation restricted to the boundary block reproduces eq:bdy-EE … their K solves the IKKT EOMs; NAMCG fibre K is NOT required to solve EOMs … stationarity cannot be inherited."
- **Anchor uniqueness:** the anchor sentence "Missing step (iii) is the microscopic-dynamics input itself" occurs exactly once (appH L10106, the 336 Tube-geometry paragraph tail); the "Relative entropy" paragraph anchor occurs once; the 337 insertion text is not yet in the tree. All insertion-referenced labels (`eq:bdy-EE`, `eq:BY`, `eq:Sent-exp`, `ass:dictionary`, `eq:Smatrix`) are defined exactly once; `KumarSteinacker2023` exists in bib (L405–412) and is already cited in appH (L9478, L9558, L9564, L9903). No new label is introduced.
- **Verification pack re-run:** `python -I -B verify_337_r1.py` → `14 PASS, 0 FAIL`, `ALL CHECKS PASS`, exit 0, byte-identical to the captured output; sympy 1.14.0 as claimed.
- **Shared tooling:** `payload_kit.py selftest` → PASS (23 positive controls fired). `citecheck.py KumarSteinacker2023` → `NETWORK-ERROR arxiv 2312.01317 unreachable` (as the proposal recorded).
- **Ledger/frontier consistency:** avenue (2) = G.1loop-eom confirmed (ledger L10742–10748; frontier L11455–11469, `state: untried`, `dispatchable_now: yes`); "next proposal ID 337" (ledger L10768). ch17 item 7 (L743–746) and G completion levels (L499–512) match the proposal.
- **Hygiene:** no status/priority/completion label changed; spacetime and the metric remain emergent (∂M, M, K are emergent-background data); no closure by scope (item (iii) stays OPEN, nothing discharged); no process language in the insertion; no invented numbers.

**Independently re-derived:** the trace identity `h_ij(K^ij-Kh^ij)=-2K` (h^i_i=3) ⟹ `h_ijπ^ij=-K/(4πG)-τ` ⟹ `K=-4πGτ` (checks A1–A3, correct, re-verifies 336 C1); the reading algebra (B1–B3); the Einstein-tensor trace `=-R` (C1); the flat direction `d/dt(χ²/λ)=0` (D1). The bulk/boundary mismatch itself is a **type argument**, not a computation — I verified its premises (Γ_2 is a 4d bulk functional; eq:bdy-EE is a 3d boundary trace needing S_ent) and the argument that a boundary stress requires a boundary term the product construction lacks.

**Not verified (stated):** the arXiv:2312.01317 record (citecheck NETWORK-ERROR); the proposal correctly marks the KS dilaton/axion/anharmonicity content "input / not independently verified," taken from the SME scout records. This content is **not load-bearing** for the core bulk/boundary mismatch, which rests on verified corpus facts. The right-margin certificate is deferred to the integrator's `build_check.py` at splice time (the insertion is one paragraph with one short display and only short inline math — low margin risk; I did not build inside the repository).

## Findings

- **Severity: minor (required revision)** — Location: proposed insertion, closing sentence. Finding: "missing step~(iii) remains the microscopic-dynamics input **of** missing step~(i)". Reason: the natural reading of "the … input of (i)" is "an input to (i)", which **reverses** the dependency; the corpus (appH L10040–10042), the frontier gate (`gate_1_problem_A`), and the 336 record all establish that **(iii) is gated by (i)**, which is gated by Problem A — and the proposal's own R6 ("re-grounds item (iii) on its true gating step, item (i)") and "Remaining open step" (order (i)→entropy density→(iii)) confirm this. The phrase also mis-attaches 336's label "microscopic-dynamics input" (which 336 applied to (iii) itself) onto (i). Required action: reword so the gating direction is unambiguous. This is the proposal's central conclusion, so the permanent record should state it correctly. (Question for the researcher: preferred phrasing "gated upstream by missing step~(i)"; alternatives "remains OPEN and dependent on missing step~(i)" are acceptable; retaining "of missing step~(i)" is not.)

- **Severity: minor (required revision)** — Location: proposed insertion, "supplies no boundary" sentence. Finding: "∂M is available only through Assumption~\ref{ass:dictionary}, **which is missing step~(i)**". Reason: the antecedent of "which" is ambiguous, and read as "ass:dictionary is missing step (i)" it is inaccurate — `ass:dictionary` is the *retained* assumption, while missing step (i) is "a derivation, **not a retained dictionary**, of the identification between a Presentation-A boundary cut and ∂M" (appH L10091–10093); the corpus distinguishes the two (L10014–10016 vs L10091–10093). Required action: clarify that *deriving* the cut↔∂M identification (replacing the dictionary) is missing step (i).

- **Severity: minor (optional)** — Location: `verify_337_r1.py` checks C2, D2, E2, E1. Finding: C2, D2, E2 are hard-coded `check(..., True, ...)` (dead controls that verify nothing), and E1 is vacuous — `cubic = C*(X0*X1-X1*X0)*X2` with commuting sympy symbols is identically zero regardless of C, so it does not test the C=0 dependence (the script's own comment concedes this). The "14 PASS" count therefore overstates the computational content. Reason: the central claim is structural/citation-based and the proposal is honest about it (claim classification tags the mismatch "structural"), so this is not blocking. Required action: none required; recommend relabelling C2/D2/E2 as "structural notes (not checks)" or removing them, and either giving E1 non-commuting symbols or dropping it, so the count reflects actual verification.

**Observations (not findings against the integrated text):**
- The proposal's *Result* section says "the NAMCG **class** sets `C_{μνλ}=0`"; the corpus shows this is a per-statement specialisation, not a global class definition. The *insertion* text ("the statements of this appendix set `C_{μνλ}=0`") is accurate, so the manuscript text is unaffected.
- The relaxation summary ("Every relaxation that could remove the obstruction is itself Missing-step item (i)") is slightly loose: relaxations #2 (fibre scale) and #3 (anharmonicity) address the two caveats rather than item (i), though neither produces a boundary condition. The load-bearing claim — "No relaxation available within the corpus produces the boundary condition" — is accurate.
- The insertion closes with "Problem G remains open and PROGRAMME CONDITIONAL", duplicating the preceding 336 Tube-geometry paragraph's closer. This satisfies the appH convention that each new conditional paragraph closes with one scoped status sentence; the redundancy is harmless.
- The anharmonicity correspondence (KS YM anharmonicity ↔ NAMCG cubic `C_{μνλ}`) follows the SME R3 lead's framing and is not independently derived; correctly marked "not independently verified."

## Scope of what is established

**Proved/established (verified this round):** the bulk variational type of the recorded two-derivative K-dependent one-loop functional (appH L9787–9793) versus the 3d boundary-trace nature of `eq:bdy-EE` (ch12 `eq:BY`/`eq:Sent-exp`); the absence of any boundary in the product-background construction (appH L9778–9799, L10005–10050); caveat (a) (K not required to solve EOMs, appH L9799; SME R3); caveat (b) (`C_{μνλ}=0` per-statement, anharmonicity from a YM-type term, SME record); the trace identity and reading algebra (re-verifying 336); the flat direction (appH L9910). The **no-go is bounded** to the product-background, Poisson-limit, one-loop, `C_{μνλ}=0`, no-boundary hypotheses and does **not** extend to non-product backgrounds, Moyal corrections, a finite fibre, or a boundary-augmented construction (none in the corpus). It does **not** assert that `eq:bdy-EE` is false, that item (iii) is impossible, or that Problem A is closed.

**Conditional:** the identification of NAMCG's cubic `C_{μνλ}` term with the KS anharmonicity source (SME-lead framing; arXiv not re-reached).

**Open / not derived:** the derivation of `eq:bdy-EE` from the matrix theory (item (iii)) is **not** delivered; items (i), (ii), (iv) are untouched. Item (iii) remains OPEN; Problem G remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label changed. This is a bounded negative that **redirects** item (iii) to its gating step; it closes nothing.

**Relaxations that could still favour the infrared / full-GR derivation, ranked most promising first** (per the author directive on no-go follow-up):
1. **Item (i) / Problem A — derive the Presentation-A cut ↔ ∂M identification** (appH L10091–10093), replacing the retained `ass:dictionary`. This is the single hypothesis the decisive obstruction depends on ("no boundary in the construction"); a within-core route would relax exactly this hypothesis. **Most promising** — it is the upstream gate for items (iii), (iv) and the whole matrix-derived G route (appH L10040–10042; `gate_1_problem_A`).
2. **Items (i)–(ii) boundary entropy density** — the interacting condensate sector carrying α₁, α₂ so that `S_ent` entering `eq:BY` is derived rather than assumed (downstream of (1)).
3. **S4 microscopic-dynamics input** (336 avenue 1) — the true content of item (iii): a boundary variation of the matrix-theoretic effective action yielding the stationarity scalar, with the first-law route excluded by 336's vacuity criterion. Gated by (1)–(2).
4. Boundary-augmented / non-product / finite-fibre constructions — explicitly outside the current no-go's hypotheses and outside the corpus; would require new structure, not a relaxation of this package.

The proposal correctly does **not** propose the no-go-widening avenues, consistent with the 2026-11-20 derivation-first directive.

## Recommended disposition

**Revise, then integrate.** The core bounded negative is sound and the insertion is minimal, clearly bounded, correctly anchored (after the 336 Tube-geometry paragraph at appH L10106, before the Relative-entropy paragraph), and closes nothing — but the two wording defects above must be corrected before the text is integrated, since they sit in load-bearing sentences of the permanent record (one states the central gating dependency in a way that reads backwards). Apply the corrected snippet below, then proceed through `scripts/payload_kit.py` with the anchor re-verified against the live tree at integration time and the definitive `build_check.py` margin certificate run by the integrator. This is a review verdict, not merge approval; the author merges. No label change accompanies it.

## Corrected snippet

No new physics or assumptions is needed; only the two sentences are reworded (the rest of the insertion is unchanged). Smallest specific corrections:

- **Sentence 1** — old:
  `The product-background computation supplies no boundary: \(\partial M\) is available only through Assumption~\ref{ass:dictionary}, which is missing step~(i), and the reduction of the cut entropy to~\eqref{eq:Sent-exp} is a dictionary identification that is not derived.`
  new:
  `The product-background computation supplies no boundary: \(\partial M\) is available only through the infrared dictionary of Assumption~\ref{ass:dictionary}, and deriving the identification of a Presentation-A boundary cut with \(\partial M\) that would replace this dictionary is missing step~(i), which is gated by Problem~A; the reduction of the cut entropy to~\eqref{eq:Sent-exp} is a dictionary identification that is not derived.`

- **Sentence 2** — old:
  `missing step~(iii) remains the microscopic-dynamics input of missing step~(i), and Problem~G remains open and PROGRAMME CONDITIONAL.`
  new:
  `missing step~(iii) remains the microscopic-dynamics input, gated upstream by missing step~(i), and Problem~G remains open and PROGRAMME CONDITIONAL.`

Both corrections only disambiguate the dependency direction and the dictionary/missing-step distinction already present in the corpus and in the proposal's own reasoning; they add no assumption.