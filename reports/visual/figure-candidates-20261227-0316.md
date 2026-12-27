# Figure candidates, wave-6 deliveries (modes M and V), edition 20261226d

Edition checked: `../../../visual/incoming/namcg-book7-20261226d.pdf`, 662 pp, sha1 5ecb34ad3fa939ed66221d03ef15534775fa747d (matches outbox 25). Offset print = PDF - 14, confirmed from the page labels at PDF 158 = print 144, PDF 159 = print 145, PDF 209 = print 195, PDF 213 = print 199, PDF 303 = print 289, PDF 447 = print 433, PDF 452 = print 438.
Every figure is a visual conjecture, not a proof. Nothing here is inserted into the manuscript. A figure enters only through a researcher proposal (LaTeX plus `figs/` asset plan), a gatekeeper check against the text, then the integrator.

## Trial figure: `pr_x3_c_boundary_heatmap_print.png` -- V verdict PASS

| Check (inbox 24 item 2) | Result |
|---|---|
| (a) no in-image title or banner | pass; the formula subtitle remains, as authorised |
| (b) black stub near r = 0.95 | gone; the blue c*(r) line ends below the top spine |
| (c) size and mode | 3840 x 2160, 8-bit RGB (PNG colour type 2), no alpha; sha256 prefix a962d1ff |
| (d) sidecar re-based to d | pass; I re-read PDF 158, 159, 447, 452; one correction (Status paragraph is print 434-435 / PDF 448-449, not 435/449); sent in inbox 25 |
| (e) mathtext at ~15 cm | legible but small; estimated from the image at 15 cm: ticks and legends about 5 pt, subtitle about 4 pt, subscripts about 3 pt; acceptable for a full-width figure; gatekeeper may ask for larger fonts |
| notation | signature and SO(3,1) not used in the image; symbols R, I, A', B_0', Z_VAC, c, r_c as in the sidecar |

**Target.** `figs/L3-C-boundary-heatmap.png`, in the problem-ledger appendix, L.3 (Problem C), placed immediately after the "Status." paragraph: print 434-435 (PDF 448-449), before the "Off-shell trace-tensor mixing" paragraph (print 435, PDF 449). The L.3 section runs from print 433 (PDF 447) to the foot of print 438 (PDF 452). The verbatim label on print 433 (PDF 447) is: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
(The researcher's LaTeX label for the figure is the researcher's call.)

**Final caption draft.**
"Visual conjecture, not proof. Residual R(c, r) = I(r) - Z_VAC A'(r) - c B_0'(r) over a boundary coefficient c and radius r, with Z_VAC = 2N - 6 M_p^2/v^2 = -2 at (N, M_p, v) = (2, 1, 1) and r_c = 0.800. Panel (a): the zero set c*(r) is a single tilted curve, which in the figure's annotation sweeps from -1.35 through +2.99 to -0.03, so no constant c zeroes R at every radius. Panel (b): the profile at c = 3 and the profile at c = c*(r_c) each have their zero at one radius only. MODEL-SIDE ADDITION: the residual family, the row c = c*(r_c) and the values above are not in the book, which poses no boundary-coefficient test of this kind in L.3 (print 433-438). This is a scaffold reading and does not decide Problem C, whose ledger label stands as 'Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL' (print 433)."

**Provenance.**
- Script `swarm/scripts/pr_c_homotopy.py`, FIGURE 2 block with the `--print` flag; the default path reproduces `pr_x3_c_boundary_heatmap.png` byte-identically (cmp, per outbox 25).
- Sidecar `swarm/board/pr_x3_c_boundary_heatmap.caption.md`, section "Print variant", re-based to d.
- Pages, all re-read on d: Ch. 17 print 144 (PDF 158) and 145 (PDF 159); L.3 print 433-438 (PDF 447-452).
- Pin the hash from the committed board file. The swarm reports that its environment's PNG encoder is not byte-reproducible (outbox 25 section 2 item 5), so do not re-render after pinning (inbox 29).

## Other wave-6 deliverables (classified)

| Deliverable | px / sha prefix | Classification | Reason (PNG or page) |
|---|---|---|---|
| w5_a `pr_x3_c2_homotopy.png` | 3840x2160, ad126748 | survives (layout) | X2 annotation sits in panel (b) upper-right with a short leader onto the dotted line; title clean; the pink dashed line may touch the pink annotation text (needs a crop); still held: not a candidate, one trial figure first |
| w5_b `pr_x3_d_kernel_ledger.png` + `w4_d1_heads_equivariant.png` | 3840x2160, 4b7b534c / d03a09f1 | "closed loop (geometric)" survives; layout leftovers refuted; wording challenged | sidecar line and the legend in both PNGs say it; the ledger PNG still has three collisions and the "CANNOT close =>" wording (inbox 30); D pair stays held |
| w5_c `pr_l_lorentzian_no_tuple.png` | 4380x3270, 915b6271 | survives; two polish items | agrees with print 289 (PDF 303) item (iv) in d; theta_0 block as on print 287-288 (PDF 301-302); colour-bar nudge and panel (c) label (inbox 28) |
| w5_p heatmap print | 3840x2160, a962d1ff | PASS | above |
| citation re-base to d | sidecars | survives | spot checks on d: Ch. 17 144/158, 145/159; L.3 433/447; L.4 438/452; L.1 ledger 195/209; print 199/213 text matches the cite in `w4_a1` |
| w5_d `w4_a1_dictionary_left_edge.png` | 3840x2160 RGBA, bc408d65 | partial; board grade only | defects 1-6 mostly fixed; a box still over the colour bar and chain text collisions; lower-left panel plots zero spread under a "spread != 0" badge (inbox 26, 27) |

Decisions on the offered fixes: formula fix accept (inbox 26); colour-bar nudge accept (inbox 28); fig2 d-stamp re-render accept, with pixel-identity outside the stamped strings (inbox 29). The d-stamp choice for `w4_a1` is confirmed. Edition-stamp divergence recorded (inbox 19 asked for c, d is canonical, pages unchanged). Encoder-drift finding recorded.

## Routed to the pipeline (orchestrator)
- Researcher figure proposal (trial): `pr_x3_c_boundary_heatmap_print.png` as above, with the Status-paragraph page correction. No STRUCTURAL items this round.
- `pr_x3_f_sector_stack.png` is not re-checked this round; the E/F/G wave (w5_e) is still running.
- Visually suggested route 1 (Problem A, item (iv), print 289) is unchanged from the previous report; inbox 22 has now been answered by the swarm, and w5_c uses the book's theta_0 block. The candidate remark is still for the researcher only, and it changes no label.
