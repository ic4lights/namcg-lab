SCAN PASS B2 | appH L3201-6374 FULL | contradictions: none | prior-claim candidates: none

This is the second half of the appH part of the split-pass full scan for integration ordinal 133 (item 209). It is not a full scan on its own. The record must call the whole result the union of passes A, B1 and B2, not one full scan. This pass gives no verdict.

## Pins
Both pins were checked at the start and again at the end, and both match:
- `chapters/appH-microscopic-proofs.tex` (working tree): sha1 5beb9bdcf2bf702770f1c8e5c2b6580f761b236e, 6374 lines.
- `proposals/209-a-rank4-affinity-injective/payload_src_r1.tex`: sha1 f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f, 62 lines, read in full.

## Coverage log
I read every line from L3201 to L6374 with the Read tool. Very long lines were read in small batches. The journal is at C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/passB2-journal.md (batches B1-B22).

| Batch | Lines | Content |
|---|---|---|
| B1-B4 | 3201-3650 | Problem D: contractions, η-candidate, FP determinants, diffeomorphisms, no-ghost, Stueckelberg, integrable frames, diagonal invariance, tree plus induced FP |
| B5-B7 | 3651-3850 | Time-kinetic window, conjugate-coordinate gauge, HKK equivariant class, double zero / one loop / reflected form, Gibbs measure, bilocal composite, commutator lift for ass:dictionary, finite-N obstruction, ghost blocks |
| B8-B9 | 3851-4150 | Holonomy; Problem E ledger (L3895-3906); Lorentzian integral, reflection positivity, contours, signatures, kinetic tensor, fermion forms; E Status (L4145) |
| B10-B13 | 4151-4850 | Problem F ledger (L4151-4155); Hessians; Poisson-limit Presentation A |
| B14-B16 | 4851-5300 | Conjugate-coordinate class paragraphs |
| B17-B18 | 5301-5546 | β_K, tadpole, alternate-scope sector data; Problem G ledger (L5389-5392) and Status; replica obstruction; free benchmark; Missing step; relative entropy; edge-entropy paragraphs |
| B19-B20 | 5547-5594 | G edge-charge and profile-statistics series (moment map through coherence slot laws); Vacuum term; G closing summary |
| B20 | 5596-5884 | Problem H (ledger L5599-5602), Problem I (ledger L5725-5728), Problem J (ledger L5870-5873) |
| B21-B22 | 5885-6374 | J reduction, audit and Status; Problem N (ledger L6034-6036) through N Status (L6364-6365); sec:status-not (L6367-6374) |

## Status lines in range
Quoted verbatim from appH. None of them conflicts with the payload, which closes nothing in Problem A.
- **E:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." (PROGRAMME CONDITIONAL)
- **F:** "Status: OPEN. Priority: CRITICAL PATH." (PROGRAMME CONDITIONAL); a G_eff supplied as an input leaves F OPEN.
- **G:** "Status: OPEN. Priority: CRITICAL PATH." (PROGRAMME CONDITIONAL); G-model and G-external are scope-limited. The mechanism is closed conditionally and the derivation is open.
- **H:** "Status: OPEN. Priority: OPTIONAL within the phenomenological scope. Completion: PROGRAMME CONDITIONAL."
- **I:** "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted. Completion: PROGRAMME CONDITIONAL."
- **J:** "Status: OPEN. Priority: OPTIONAL within the stated ECG model. Completion: PROGRAMME CONDITIONAL."
- **N:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." N Status: "Remains Assumption~\ref{ass:EFT-a2}."

## Findings
**Contradictions with the payload: none.** Every passage in range that touches the payload's subject matter agrees with it:
- **L3786(iv), A_{4,12} solving η^{ac}ad_a ad_c = 0.** I re-derived Σ_a w_a ad_a² = (w0−w1)·diag(0,0,1,1), since ad_2² = ad_3² = 0. A solution therefore needs w0 = w1. This matches the payload's unsplit weights.
- **L5434, Problem G.** The matrix-derived route "depends on Problem~A", which matches the payload leaving Problem A open.
- **L5837(ii), Problem I.** The ass:dictionary route keeps the dictionary's conditionality and cannot discharge the matrix-derived label, which matches the payload.
- **L6057-6124, the Problem N chart-family paragraph.** It refers to the rank-4 chart family of sec:status-A and records "close nothing in Problem~N". It sends the label question to the A missing step, which the payload leaves open.
- **L6255-6256, the kinetic-sign no-go for ass:dictionary.** It says "Problems~A and~N remain open", which matches the payload.

**Duplicate or conflicting labels: none.** No `\label` is defined twice across `chapters/*.tex`, and the payload defines no `\label`.

**Status text the payload would contradict: none.** Every status line and closing sentence in range keeps its problem OPEN or "closes nothing", and the payload changes no label.

**PRIOR-CLAIM-ERROR candidates: none.**

**Minor notes (none blocking, none caused by the payload):**
- **Possible notation confusion (L6063-6088).** The Problem N paragraph uses plain `U_0` for the flip. The payload uses calligraphic `\mathcal U_0` for the group and `\mathcal D_0` for the domain. The glyphs differ, so there is no actual clash. A reader might still confuse them, so the integrator could note it.
- **L5394 hard-codes "Chapter~12".** This breaks the `\ref` convention. The line predates the payload.
- **L5170 corrects itself in the text.** It fixes the sign of Fin for two earlier paragraphs. The line predates the payload and is not materially false.
- **L6256/L6257 and L6286-6287: spacing only.** A paragraph runs straight into `\paragraph` without a blank line, and there is a double blank line. Neither affects the output.

END OF SCAN PASS B2 209
