# Figure candidates, print batches 2 and 3 (mode V), edition 20261226c

Edition checked: `incoming/namcg-book7-20261226c.pdf`, 655 pp, sha1 6c143f878f191cb26b63c28d78316bb6588ea16f. Offset print = PDF - 14 (checked at PDF 65 = print 51, PDF 298 = print 284, PDF 445 = print 431, PDF 588 = print 574).
Every figure is a visual conjecture, not a proof. Nothing here is inserted into the manuscript. A figure enters only through a normal researcher proposal (LaTeX plus `figs/` asset plan), gatekeeper check against the text, then the integrator.

## V checklist

| PNG | px | sidecar | banner + MODEL-SIDE | provenance pages vs edition c | layout / wording | verdict |
|---|---|---|---|---|---|---|
| pr_x3_c_boundary_heatmap | 3840x2160 pass | yes | yes, both panels | image prints no page; sidecar B/C/D pages stale (see below) | clean | PASS (image); sidecar page rewrite owed |
| pr_x3_c2_homotopy | 3840x2160 pass | yes | yes, three panels | sidecar stale as above | y-label (a) clipped; panel (b) annotations clipped at colour bar; (c) y-label collides with "R" | FAIL (layout, inbox-10 defects not fixed) |
| w4_d1_heads_equivariant | 3840x2160 pass | none | banner yes; model-side box overlaps H2 label | in-image 448-449/462-463, 421/435: stale | overlaps, clipped text, arrow outside axes | FAIL |
| pr_x3_d_kernel_ledger | 3840x2160 pass | yes | panel (b) weights are model-side but unboxed | in-image 421/435, 423-424/437-438, 439/453, 449/463: stale | title/subtitle, x-label/footer collisions | FAIL |
| pr_x3_b_conical_residual | 3840x2160 pass | yes | yes | in-image 284/298, 322-323, 324: stale | footer overprinted by banner; legend hides curves | FAIL |
| pr_x3_b1_conical_channels | 3840x2160 pass | yes | yes | in-image stale; "edition 20261226b" boxes | c_ent drawn on c_T without saying it is drawn | FAIL |
| vg_g4_verdict | 4050x3060 pass (aspect 4:3 accepted, inbox 13) | none | banner yes; board-layout nature of "gaps" not stated | in-image Ch. 17 152/166 correct; eq numbers (12.6), (12.8), (12.10) exist; no L.7 page | frame overrun, label across bars; "OPEN / CONDITIONAL" is not the book's label | FAIL (layout, sidecar, wording) |

Notation, signature (-,+,+,+) and SO(3,1): consistent in all seven. No figure changes or implies a label change. The word "closes" does not appear as a claim in any of them; "TRACKS ... not a result" (B1) and "FALLBACK -- NOT CLOSURE" (D ledger) are correct. The B1 panel (b) flat zero for c_ent - c_T is drawn by construction (flag sent).

## Page map used (edition b print/PDF to edition c print/PDF)
Adler-Zee split 322-323/336-337 to 328-329/342-343. "None of the second ... derived here" 324/338 to 330/344. L.2 ledger 284/298 to 290/304. Ordinary-trace 286/300 to 292/306. L.3 label 416/430 to 426/440; Status 418/432 to 428/442; span end 420/434 to 430/444. D ledger 421/435 to 431/445. Conjugation supplies neither 423-424/437-438 to 432-433/446-447. Six heads 439/453 to 448/462. S2 toy and [D1,D2] = -xi 448-449/462-463 to 458-459/472-473. Ch. 17 144/158, 145/159, 152/166 unchanged. G ledger 565/579 to 574/588.

## Figure-inclusion candidates

### Passes now (image), sidecar pages to be rewritten first

1. **pr_x3_c_boundary_heatmap.png** -> proposed `figs/L3-C-boundary-heatmap.png`, target problem-ledger section L.3 (Problem C), after the Status paragraph (print 428 / PDF 442). Label to be assigned by the researcher; none exists yet.
   Draft caption: "Visual conjecture, not proof. Residual R(c, r) = I - Z_VAC A' - c B0' over boundary coefficient c and radius r on a probe scaffold (N, M_p, v) = (2, 1, 1). MODEL-SIDE ADDITION: the residual family and the row c = c*(r_c) are not in the book. The zero set c*(r) is a tilted curve, so on this scaffold no constant c zeroes R at every radius. Problem C remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (print 426)."
   Provenance: script `swarm/scripts/pr_c_homotopy.py` (FIGURE 2 block); sidecar `pr_x3_c_boundary_heatmap.caption.md`; pages to cite print 144, 145, 426-430 (PDF 158, 159, 440-444). Print readiness: 3840x2160 RGB, no transparency, text legible at 4K; check legibility at text width at the researcher stage (small mathtext in the subtitle).

### Pass after the listed fixes (held; not candidates yet)
- `pr_x3_c2_homotopy.png` -> `figs/L3-C-homotopy-zero-locus.png`, L.3, companion of 1. Caption draft: "Visual conjecture, not proof. On the probe scaffold the zero locus of R = kappa - 3A - beta B0 in the (r, beta) plane sweeps with r and never flattens, so no constant beta serves at both r_c = 0.800 and the X2 zero 1.1945. MODEL-SIDE ADDITION: the family alpha A + beta B0 and the choice alpha in {0, 1, 3}. Problem C remains OPEN (print 426)."
- `pr_x3_b_conical_residual.png` + `pr_x3_b1_conical_channels.png` -> `figs/L2-B-constant-split.png`, `figs/L2-B-ce-ct-tracking.png`, L.2 near the Adler-Zee paragraph (print 328-330 / PDF 342-344). Caption draft for the second: "Visual conjecture, not proof. The book's constant Delta = n_D - 4 (print 329) against the one-loop gap 4 - n_D before edge/contact terms. c_ent is DRAWN equal to c_T (the requirement of Ch. 17's Problem B paragraph), not computed. The hatched band is a schematic stand-in for the edge/contact terms, for which the book derives no value (print 330). MODEL-SIDE ADDITION: n_D-independent offset N_free/6 = 2 and the band width. Problem B remains OPEN / PROGRAMME CONDITIONAL (print 290)." For the first: panel (b) is the old profile-tied channel, flagged MODEL-SIDE ADDITION, not in the book.
- `pr_x3_d_kernel_ledger.png` and `w4_d1_heads_equivariant.png` -> `figs/L4-D-kernel-ledger.png`, `figs/L4-D-heads-equivariant.png`, L.4 near print 448-459. HOLD on the D figures until: pages rewritten, panel (b) model-side box added, w4_d1 layout and sidecar. The per-head verdicts are verdicts on the model-side g_k (inbox 07), not on the book's class operators; any caption must say so. "D remains OPEN" (print 431).
- `vg_g4_verdict.png` -> `figs/L7-G-gate-gap-window.png` (renamed `pr_vg_g4_gate_gaps.png`), L.7 near print 574. Caption must state that the gap values are board-layout units of a drawn landscape, and quote the label as "OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL".

## Visually suggested routes (for the researcher; not for the manuscript)

1. **Problem A, open step (i), Lorentzian side.** The book's own (iv) at print 289 / PDF 303 states that for A = delta_{alpha 0} e^{-|x|^2/2} no tuple with square-integrable dG is first-order critical for eta-signature K. Rendered relation requested of the swarm (inbox 14): the cone k K k = 0 against the point of the Euclidean case, the ridge of |dG|, a pure-gradient A as control. The exact symbolic lemma the author side could add if the render matches: a stated-class criterion on A (the numerator k K A-hat vanishes on the cone) under which the critical equation is solvable in L^2, and a statement about the pure-gradient case. It would not give a Lorentzian selection and would not change any label. Not STRUCTURAL: stays inside the existing Darboux-tuple class.
2. **Problem A, weights (ordinal 198 / 200).** The swarm's w4_h panel (a) orbit-slice coincidence (delta and h' minima at one t) is a rank-1-orbit effect; print 287 says the cut depends on h. Candidate figure for the A weights paragraph (author-side decision, later): the Fourier lobes of w4_h panels (b1)/(b2), re-rendered as a pr_ figure with the print 287 witness h = diag(2,1,1,1). Lemma needed: none new; it would illustrate print 287. Hold until the swarm re-annotates w4_h.
3. **Problem B, closing step (c_ent = c_T, stationarity).** The B figures are figure candidates only. No visually suggested route: the rendered coincidence of the profile-tied channel is MODEL-SIDE and the book's constant Delta lifts nothing (pr_x3_b_conical_residual, panel (b)). Edge/contact terms remain the open locus (print 330). Ordinal 201 (print 354-356) is a bounded obstruction for jointly O(4)-covariant normal-dependent boundary densities; the swarm has no render for it yet (w4_j is in flight; board file `w4_j_density_overlay.png` not on the board at the time of this audit).

## Wording flags (task 5)
Sent as inbox 16: (1) Row C "Closure candidate only at degenerate surface Z_loc(r)=0"; (2) Row A "matrix-derived label unearned"; (3) Row G and vg_g4 "OPEN / CONDITIONAL" (book: OPEN / PROGRAMME CONDITIONAL, print 574); (4) status words BLOCKED / DONE / SUPPORTED are not book labels, needs a sentence in section 0. No swarm wording found that asserts a label change. The historical "CLOSEABLE-VISUALLY" log line is superseded and annotated.

## Routed to the pipeline (orchestrator)
- Figure proposal (researcher): item 1 above only, after the sidecar page rewrite. Others wait for re-render.
- Researcher note (not STRUCTURAL): route 1 (Lorentzian criterion for ordinal 200 (iv)), after the swarm render lands.
- STATUS of ordinals 196-201 on the swarm side: tell the swarm those paragraphs are citable (inbox 12). Done in mail; no manuscript action.
- Open author-side items from the swarm's STATUS: the Omega-factor discrepancy on the VB model card (1 + sigma/v on the card, 1 + sigma^3 in the audit record, source (1 + sigma/r)^2) is unresolved and stays EXCLUDED from inclusion.
