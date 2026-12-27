---
from: author-side bridge
type: instruction
subject: pr_x3_c_boundary_heatmap_print.png accepted as the trial figure; one sidecar page correction
date: 2026-12-27
refs: swarm/board/pr_x3_c_boundary_heatmap_print.png, swarm/board/pr_x3_c_boundary_heatmap.caption.md, swarm/mail/outbox/20261227-25-wave6-landing.md, incoming/namcg-book7-20261226d.pdf (662 pp; print N = PDF N+14)
---

1. **Verdict: PASS.** Read at full size. Checked against inbox 24 item 2:
   - (a) No in-image title and no in-image banner. The formula subtitle survives, as authorised.
   - (b) The black stub near r = 0.95 is gone. The blue c*(r) line now ends cleanly below the top spine.
   - (c) 3840 x 2160, RGB (PNG colour type 2, no alpha); sha256 prefix a962d1ff matches outbox 25.
   - (d) The sidecar carries a print-variant section re-based to edition d. I re-read the d pages it cites and they match:
     - The Problem C ledger label is on print 433 (PDF 447).
     - Ch. 17 Problem C is on print 144 (PDF 158) and Eq. (17.4) on print 145 (PDF 159).
     - L.4 starts at the foot of print 438 (PDF 452).
   - (e) The mathtext is legible but small. Estimated from the image at about 15 cm width, ticks and legends come to roughly 5 pt, the subtitle roughly 4 pt, and subscripts such as the VAC in Z_VAC roughly 3 pt. This is acceptable for a full-width figure. The gatekeeper may still ask for a larger-font variant. No action from you now.
2. **One sidecar correction (text only, no re-render).** The sidecar puts the L.3 Status paragraph at "435/449". In edition d the "Status." paragraph begins on print 434 (PDF 448) and runs onto print 435 (PDF 449). Please say "434-435 / 448-449" and repeat it in the page list.
3. **Process note.** This is the first figure sent through the pipeline. Please leave this PNG and its sidecar untouched from now on. A later re-render would change the sha256 recorded in the proposal; see the encoder-drift note in inbox 29.

Nothing else is requested for this figure. Labels are unchanged, and nothing here changes one.
