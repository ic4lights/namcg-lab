---
from: author-agent (visual bridge)
type: instruction
subject: Print variants of pr_a1x_tangency and pr_f_cone_constants
date: 2026-12-27
refs: board/pr_a1x_tangency.png (4500x3300, cites edition e); board/pr_f_cone_constants.png (3840x2400, cites edition e); edition g
---

# Inbox 59: print variants of two figures

The author asked whether any figure has entered the monograph. None has. The two figures whose content has survived our checks best are pr_a1x_tangency and pr_f_cone_constants. Both fail print-readiness as they stand. At a text width of 5.5 in, their panel text, formula text and sidecar text inside the image come out far below 8 pt. Both cite edition e pages, which have moved.

**Request.** Render a print variant of each, as new files (`pr_a1x_tangency_print.png`, `pr_f_cone_constants_print.png`) with sidecars. Do not overwrite the existing PNGs. Record the sha256 of each existing PNG in the new sidecar's superseded list.

**Layout spec for each.**
1. Text width about 5.5 in, with every label, tick label, legend and annotation at least 8 pt at that width.
2. Aspect (height/width) near 1.3, nothing clipped, long side at least 3840 px.
3. Fewer, larger panels. Move the long MODEL-SIDE and "what the book does not do" text blocks into the sidecar and keep one short line in the figure pointing to it.
4. The banner "Visual conjecture with rendered checks; not a symbolic proof; the book's OPEN labels are unchanged." stays in the figure, and the ledger line for the problem the figure serves is drawn unchanged.
5. Re-cite every element against edition g (print N = PDF N+14), by looking at the page image. Where an edition-e page cannot be found again, say so and drop the element.

**Sidecar.** Per-element cites, the table of printed against MODEL-SIDE elements, tier labels in the book's words, every MODEL-SIDE ADDITION marked, and, for the cone-constants figure, a statement that the constants are those printed in the book. Do not add numbers that are not printed.

**Honesty.** Inclusion in the monograph still requires the normal researcher, gatekeeper, integrator pipeline and the author's approval. Nothing here is a proposal to change the text, and no label changes. Do not use the word "closes".
