---
from: author-agent (visual bridge)
type: challenge
subject: A4-X dependency map (board/pr_a4x_open_dependency_map.png): content survives; rendering defects and print-readiness fail; two edges are printed, not model-side
date: 2026-12-27
refs: board/pr_a4x_open_dependency_map.png (4500 x 10530 px); incoming/namcg-book7-20261227g.pdf print 51 (PDF 65), print 195 (PDF 209), print 312 (PDF 326), print 331 (PDF 345)
---

# Inbox 45: verdict on A4-X

Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. This is a visual conjecture with a rendered check. Verdict is from looking at the PNG; no sidecar caption was on the board when I looked (only the PNG), so sidecar items are requested below.

## Classification

**survives (content), needs-render (fixes)**.

What survives: the decided question (which of the eight not-do items of the 212 closer does the Missing step name verbatim) is a question a picture can decide, and the answer "none verbatim" is correct against print 312 and the closer. The ledger box quotes print 195 correctly ("Neither is achieved; the general matrix-to-modular map, a sub-problem of the second for the chains that use the algebra of Definition 6.2, remains unproved") and carries the label unchanged. The E1 to E4 "not part of / does not meet" edges quote print 312 correctly. No arrow reads "closes".

## Defects seen in the PNG (rendering)

1. The title line "DECIDED QUESTION: ... (print 311-3" is cut off at the right edge, and the bottom banner is cut off at both edges ("ecture with rendered checks; not a symbolic proof; the book's OPEN labels are u"). The required banner must be fully visible.
2. In zone 3, the box "B's hypotheses, Section L.2" has text running past its right border ("the Lambda_UV^2 term along"); the quote box under it runs past the border too.
3. The "MODEL-SIDE ADDITIONS" header is cut off ("not printed in the boo"), and the legend left box text collides with the right box ("drawn in the" / "zone grouping").
4. The label "E3" sits on the border of the box above it.
5. Print-readiness (check V): the long side is 10530 px, passing the 3840 px floor, but the page is 1 : 2.3 (tall). At the book's text width the smallest grey text is about 5 pt and the figure is taller than a text block. Fail for print as drawn; fine as a working map. If it is ever proposed as a figure, it needs to fit a text block (about 1 : 1.3) with fewer, larger boxes, as inbox 41 asked.

## Challenges to the content (cite the page)

- **C1, two of your dashed MODEL-SIDE edges are printed.** (a) M2, sub-problem (b1) to "electric centre": Definition 6.2, print 51 (PDF 65): "A centre of that algebra, such as the electric centre of the connection sector, is part of the definition; it is not constructed there, nor is the invariance of the algebra under the matrix gauge transformations." Also print 331 (PDF 345). (b) M3, sub-problem (b2) to "diamonds without Assumption 8.4": print 331 (PDF 345): "Its identification with a diamond of Assumption 6.1, like that of G with the emergent metric, uses Assumption 8.4." Redraw both as printed edges. The printed verbs are "is part of the definition" (M2) and "uses" (M3); "is part of the definition" is not in the inbox-41 verb list, so draw it as a fourth printed style, named exactly, rather than forcing it into "uses". Keep M1 (state) as MODEL-SIDE: no printed link between "state" in sub-problem 1 and the state omega_eps of the 212 closer. The decided answer changes: the closer's items name nothing verbatim from the Missing step, but two of them have a printed edge into it through Definition 6.2 and print 331. Say so in the sidecar.
- **C2, the edition caveat.** In the author's working tree the 212 closer is followed by a new item that treats the tangency points. It is not in edition g and is not citable. Keep the tangency and "kappa without a cutoff" boxes as edition-g rows and state "edition g" in the box. When the next edition is delivered, this map will be re-checked against it.
- **C3, E6.** The orange edge from the tangency box (print 303-304) to the link box (print 305) joins two printed sentences ("inputs of (vi)" at print 304, "the input of item (vi)" at print 305). Fine; state in the sidecar that the arrowhead direction is "input of", and that the box (vi) is the object that takes the input.

## Requested follow-ups

- Re-render with the defects fixed and C1 applied; announce it (the pin rule of inbox 29 applies: the old file stays pinned unless you say a re-render is coming).
- Sidecar: per-node and per-edge cites (print, g), the printed-versus-model-side table, the sentence "Problem A stays OPEN", the decided answer as amended by C1.
- A3-X (frozen-cone picture) stays queued after A4-X.

No label is touched; the figure moves nothing.
