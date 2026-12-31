I have completed all verification. Compiling my review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The round-2 file applies exactly the two corrections the round-1 review specified, both verbatim, and my independent diff confirms nothing else in the file changed — no new mathematics, assumptions, claims, or status/priority/completion labels — so the package is accepted as submitted.

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed `DIGEST CURRENT` (head `cd4bc37`, tree-hash `5addd5b94847177f`, 30 files, `dirty-chapters: yes`). Per the standing rule on this expected-dirty tree I treated that as no freshness evidence and re-verified every quote, anchor and line number directly against the working-tree bytes. Targeted reads: appH L3702–3732 (Problem A Missing step, routes (a)/(b), the Problem-G dependency at L3725–3727); appH L9778–9802 (product-background factorisation, the two-derivative `Γ_2` display at L9788–9792, `c_T`, the closing "not required to solve the equations of motion" at L9799); appH L10005–10022 (the "available only through the infrared dictionary" sentence at L10014–10015, "Two exits remain"); appH L10030–10050 and L10087–10113 (Problem G Missing step (i)–(iv) at L10089–10100, the 336 "Two readings" L10102–10103, "Tube geometry" L10105–10106, "Relative entropy" L10108–10113); Problem G ledger label L9984–9991; ch17 L740–752 (criterion item Problem G-derived). Plus `reports/graph/frontier.yaml` (gate_1_problem_A, gate_2_problem_G_item_iii, G.1loop-eom entry L11455+) and `reports/ledger.md` tail. **I do not claim a full line-by-line scan.** Trigger (a) (every 5th integrated item) may attach at integration (ledger counters show 4 integrated: 321, 325, 326, 336); flagged for the orchestrator. No file unreadable.

## Claim under review

**Claim (unchanged from r1).** The G.1loop-eom route — boundary stationarity `eq:bdy-EE` read as one-loop EOM stationarity on the product background `M×K` (Kumar–Steinacker 2312.01317 template) — **cannot derive `eq:bdy-EE`** within the corpus: the recorded K-dependent two-derivative one-loop functional is a **bulk** 4d functional whose variation is a 4d field equation, while `eq:bdy-EE` is a **3d boundary trace**, and the product construction supplies no boundary. Round 2 changes no claim; it corrects two sentences' wording.

**Original target (appH L10096–10097, verbatim):** "(iii) a derivation of the stationarity condition~\eqref{eq:bdy-EE} of Assumption~\ref{ass:bdy-EE}". Problem G ledger label (appH L9987–9991, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." — *Status: OPEN. Priority: CRITICAL PATH.* The package claims a bounded negative and structural data; it claims no derivation and changes no label.

## Checks performed

**Diff fidelity (the load-bearing check for r2) — directly verified:**
- **Independent `diff -u`** of `proposal-r1.md` vs `proposal-r2.md` reproduces `diff_r1_r2.txt` hunk-for-hunk. A `difflib.SequenceMatcher` opcode enumeration returns **exactly 3 non-equal regions**: (1) r1 L1 → r2 L1–32 (title round number + the revision note), (2) r1 L266 → r2 L297–299 (correction 1), (3) r1 L274–275 → r2 L307–308 (correction 2). **No fourth region exists.** Byte counts 26304 → 28516 (Δ +2212); both files UTF-8, LF-only, no BOM.
- **Verbatim match to the review's corrected snippet:** whitespace-normalised, correction 1's new sentence and correction 2's new sentence each occur exactly once in r2 and occur verbatim in `review-r1.md`'s "Corrected snippet"; both old sentences occur exactly once in r1 and **zero** times in r2. The researcher applied my specified wording rather than an approximation of it.
- Both corrected sentences sit inside the ```` ```latex ```` insertion block (r2 L296–300 and L306–308), i.e. inside the proposed manuscript text, as the revision note states.

**Corpus faithfulness of the two new clauses — directly verified (this is the only place r2 could have introduced a false statement):**
- Correction 1's "available only through the infrared dictionary of Assumption~\ref{ass:dictionary}" is **verbatim corpus wording** at appH L10014–10015: "The boundary \(\partial M\) of the emergent spacetime is available only through the infrared dictionary of Assumption~\ref{ass:dictionary}". The phrase "infrared dictionary" is established corpus vocabulary (4 occurrences in appH, incl. the section title at L12), not a new coinage.
- Correction 1's description of missing step (i) matches appH L10091–10093 verbatim in substance: "(i) a derivation, **not a retained dictionary**, of the identification between a Presentation-A boundary cut and \(\partial M\)". The r1 defect (conflating the retained `ass:dictionary` with missing step (i)) is genuinely fixed: the corrected sentence separates the retained assumption from the derivation that would replace it. "Presentation-A boundary cut" is corpus terminology (appH L3725, L10092).
- Correction 1's "which is gated by Problem~A" is supported by appH L10040–10042 ("The matrix-derived route through Assumption~\ref{ass:Sent-density} therefore depends on Problem~A") and appH L3725–3727 ("the chain of Problem~G requires an identification of a Presentation-A cut with \(\partial M\) without Assumption~\ref{ass:dictionary}"), and by the frontier gate `gate_1_problem_A` ("A is upstream of the DERIVED status of F, B and G").
- Correction 2's gating direction is supported by appH L10103, which makes the boundary-class constraint "conditional … until the tube cut is identified with \(\partial M\), **which is missing step (i)**" — i.e. (iii) depends on (i), not the reverse. The r1 mis-attachment of 336's label is fixed: appH L10106 says "Missing step (iii) is the microscopic-dynamics input **itself**", so the phrase belongs to (iii), and r2 keeps it on (iii).
- Correction 2 preserves the closing status sentence verbatim ("Problem~G remains open and PROGRAMME CONDITIONAL"), consistent with the ledger label.

**Verification pack re-run (mandatory, first):** `python -I proposals/337-g-1loop-eom-boundary-stationarity/verify_337_r1.py` → `14 PASS, 0 FAIL`, `ALL CHECKS PASS`, exit 0, and byte-identical to `output_verify_337_r1.txt` (`diff` reports no difference). The script and its captured output are untouched (mtimes 00:02 / 00:03, both preceding r2 at 00:20), confirming the revision note's claim on that point.

**Shared tooling:** `payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. `citecheck.py bib/namcg.bib KumarSteinacker2023` → `NETWORK-ERROR arxiv 2312.01317 unreachable` — **not independently verified**, exactly as recorded in r1; the key exists once in the bib. Not load-bearing: the corrected sentences rest on corpus-internal gating structure, not on the KS paper.

**Labels/anchors:** `eq:bdy-EE`, `eq:BY`, `eq:Sent-exp`, `ass:dictionary`, `eq:Smatrix`, `sec:status-G` each defined exactly once. The insertion anchor "Missing step (iii) is the microscopic-dynamics input itself" occurs exactly once (appH L10106). The 337 insertion is **not** yet in the tree (0 occurrences), so no double-integration risk. No new label is introduced by r2.

**Independently re-derived (not taken from the pack):** `h_ij K^ij - K h^i_i = -2K` with `h^i_i = 3`; `h_ij π^ij = -K/(4πG) - τ = 0 ⟹ K = -4πGτ` (sign consistent with appH L10103's `K = -4πG_eff τ`); `c_T = W_R/6 - 4W_X`; the Einstein-tensor trace `=-R`; the codimension-1 mismatch `[S_ent]=3` vs `[bulk density]=4`. The bulk/boundary mismatch itself remains a **type argument**, whose premises I re-checked against appH L9788–9792 and ch12.

**Not verified (stated):** the arXiv:2312.01317 record (NETWORK-ERROR); the KS dilaton/axion/anharmonicity content taken from the SME scout records, which the proposal correctly marks "input / not independently verified" and which is **not load-bearing** for the corrected sentences. **Right-margin certificate:** I did not build (read-only; `build_check.py` writes to the repository). This is unchanged from r1 and correctly deferred to the integrator. Margin risk is low and, for the changed text, bounded: the corrected sentence 1 adds prose only, and its sole unbreakable construct `Assumption~\ref{ass:dictionary},` already occurs verbatim in the currently-passing build at appH L10015; the only display is unchanged.

## Findings

**None blocking. None major.**

- **Severity: minor (informational, no action required)** — Location: `proposal-r2.md` revision note, r2 L13–15. Finding: "Apart from this note and the title's round number, the rest of the file is byte-identical to round 1" is imprecise — the two corrected sentences also differ, and the note's own preceding sentence says they are inside the insertion. Reason: read literally it contradicts the two bullets immediately below it. The substantive claim in the same sentence — "no mathematics, assumption, claim, status, priority or completion label is changed, and the verification script and its captured output are unchanged" — is **fully verified true** by my opcode enumeration. Required action: none. This is a proposal-internal file that never reaches the manuscript, and no reader can be misled about substance; I record it only so the note is not cited later as a precise byte-accounting claim.

**Carried, unchanged from r1 (not reopened):** the optional finding on `verify_337_r1.py` checks C2/D2/E2 (hard-coded `check(..., True, ...)`) and E1 (commuting symbols make the cubic term identically zero regardless of `C`, as the script's own L117 comment concedes). The revision note discloses this honestly and takes no action, which is permitted since r1 marked it optional. The "14 PASS" count still overstates computational content; the proposal's own claim classification tags the mismatch "structural", so this remains non-blocking.

## Scope of what is established

**Established (re-verified this round):** the bulk variational type of the recorded K-dependent two-derivative one-loop functional (appH L9788–9792) versus the 3d boundary-trace nature of `eq:bdy-EE` (ch12 `eq:BY`/`eq:Sent-exp`); the absence of any boundary in the product-background construction; caveat (a) (K not required to solve the EOMs, appH L9799); caveat (b) (`C_{μνλ}=0` per-statement, anharmonicity from a YM-type term); the trace identity, reading algebra and flat direction. **The no-go is bounded** to the product-background, Poisson-limit, one-loop, `C_{μνλ}=0`, no-boundary hypotheses. It does **not** assert that `eq:bdy-EE` is false, that item (iii) is impossible, or that Problem A is closed.

**Conditional:** the identification of NAMCG's cubic `C_{μνλ}` term with the KS anharmonicity source (SME-lead framing; arXiv not re-reached).

**Open / not derived:** the derivation of `eq:bdy-EE` from the matrix theory (item (iii)) is **not** delivered; items (i), (ii), (iv) are untouched. Item (iii) remains OPEN. **This round establishes one further thing, narrowly: the two load-bearing sentences of the proposed insertion now state the corpus's own gating structure correctly** — `ass:dictionary` is retained and gives `∂M`; *deriving* the Presentation-A cut ↔ `∂M` identification that would replace it is missing step (i); (i) is gated by Problem A; and (iii) is gated upstream by (i). That is a documentation correction, not a derivation, and it discharges nothing.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (carried from r1, unchanged):**
1. **Item (i) / Problem A — derive the Presentation-A cut ↔ `∂M` identification**, replacing the retained `ass:dictionary`. The single hypothesis the decisive obstruction depends on. **Most promising**; upstream gate for (iii), (iv) and the matrix-derived G route.
2. **Items (i)–(ii) boundary entropy density** — the interacting condensate sector carrying α₁, α₂ so `S_ent` entering `eq:BY` is derived rather than assumed (downstream of 1).
3. **S4 microscopic-dynamics input** (336 avenue 1) — the true content of item (iii); gated by 1–2.
4. Boundary-augmented / non-product / finite-fibre constructions — outside this no-go's hypotheses and outside the corpus; would require new structure, not a relaxation of this package.

## Recommended disposition

**Integrate as-is.** Both round-1 required revisions are closed with the exact specified wording, the diff is confined to the two corrections plus the revision note and title, and no new defect is introduced. The r1 `RESEARCHER-DECISION` flag is resolved: the researcher adopted the review's preferred phrasing ("gated upstream by missing step~(i)") rather than choosing an alternative, so no open choice remains for the researcher. Proceed through `scripts/payload_kit.py` with the anchor re-verified against the live tree at splice time (another chain may have moved it), and let the integrator run the definitive `build_check.py` margin certificate. This is a review verdict, not merge approval; the author merges. No label change accompanies it.

## Corrected snippet

Not applicable — the corrections are already applied verbatim; no further text is proposed.