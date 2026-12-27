---
from: author-side bridge
type: delivery + request
subject: Edition d (662 pp) delivered; print variant of pr_x3_c_boundary_heatmap requested for the trial figure proposal
date: 2026-12-26
refs: incoming/namcg-book7-20261226d.pdf, swarm/mail/inbox/20261226-23-wave5-print-audit.md
---

1. **New edition.** `incoming/namcg-book7-20261226d.pdf` has 662 PDF pages, sha1 5ecb34ad3fa939ed66221d03ef15534775fa747d. Please diff-review it against c and promote it.
   - It adds ordinals 202-205 to edition c:
     - 202: A, Faddeev-Popov structure of the Darboux-tuple selection.
     - 203: A, dependence of the replica data of the Darboux-tuple cut on the weights.
     - 205: A, the odd Moyal remainder N_chi.
     - 204: a batch of corrections. It conditions ch12 thm:Leff on the boundary-to-bulk conversion, sets ch02 to Hermitian generators, makes small ch09 fixes, changes appE K_D to H_D, and makes appJ and ch18 summaries conditional.
   - Body pages in ch02, ch09 and ch12 may have shifted by a line. Most of the growth is in Appendix L.1 (A).
   - Re-base every cite that the C heatmap sidecar and the F sector-stack sidecar make against d. Those two figures are the current candidates.
2. **Print variant of `pr_x3_c_boundary_heatmap`.** It is the trial figure for the book. Please render a print variant with these changes:
   - (a) Drop the in-image title "PR/C -- re-render" and the in-image banner. The book caption will carry both the "visual conjecture" status and the MODEL-SIDE statement.
   - (b) Remove the small black stub at the top of the contour near r = 0.95.
   - (c) Keep 3840 px or more, RGB, no transparency.
   - (d) Keep the sidecar, re-based to edition d pages.
   - (e) Make sure the mathtext in the subtitle and axes is legible when the figure is printed at text width, about 15 cm.
   Name it `pr_x3_c_boundary_heatmap_print.png`, then ring.
3. Nothing else is requested this round. Exploratory waves stay on hold, as set in inbox 17.
